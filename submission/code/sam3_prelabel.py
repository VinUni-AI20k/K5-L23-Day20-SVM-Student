"""Convert real SAM3 video predictions to CVAT tracks (Python standard library only).

Inference runs separately in the existing SAM3 Docker runtime, not in svmlab.
This file never assigns accept/edit/delete, agreement, QC, or human decisions.

Example:
  py submission/code/sam3_prelabel.py --predictions data/prelabel/VN08/predictions.json \
      --out submission/prelabel/N15_VN08_model.xml

To include the four additional Road classes, also supply:
  --extra-predictions data/prelabel/VN08/extra4_predictions.json

After reviewing job 137, export CVAT for video 1.1 and prepare its submission copy:
  py submission/code/sam3_prelabel.py --review-export C:/path/to/download.zip \
      --out submission/prelabel/N15_VN08_huy.xml
This scrubs private metadata and restores the verified VN08 dimensions if CVAT's
image-sequence export omits them. It does not edit any annotation geometry.

Import the XML into the matching 20-frame CVAT task, review the machine tracks,
then export N15_VN08_huy.xml and run svmlab.prelabel_acceptance on the two files.
Keep predictions.json: it records prompts, model IDs, settings and input hashes.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from svmlab.cvat_video import (
    Shape, Track, Video, parse_bytes, private_metadata, source_path_fields, to_xml,
)
from svmlab.taxonomy import LABELS, cvat_labels

SCOPE = {"lane", "road_curb", "drivable", "traffic_sign", "traffic_light"}


def combine(base: dict, extra: dict) -> dict:
    """Merge real model runs; namespace native IDs by label and run."""
    if extra.get("schema") != "day20-sam3-road-extra-v1":
        raise ValueError("Unknown additional-predictions schema")
    for key in ("clip", "width", "height", "n_frames", "source_files"):
        if base[key] != extra[key]:
            raise ValueError(f"Different model input: {key}")
    attempted = set(extra["classes_attempted"])
    if attempted != SCOPE - {"drivable"}:
        raise ValueError("Additional run must attempt all four remaining Road classes")
    if [f["frame"] for f in extra["frames"]] != list(range(20)):
        raise ValueError("Additional run must contain exactly 20 ordered frames")
    keys = sorted({(o["label"], o["native_id"]) for f in extra["frames"] for o in f["objects"]})
    if keys != [tuple(k) for k in extra["native_track_keys"]]:
        raise ValueError("Additional model IDs do not match its predictions")
    if any(label not in attempted for label, _ in keys):
        raise ValueError("Unexpected additional model class")
    merged = copy.deepcopy(base)
    base_ids = sorted({o["native_id"] for f in base["frames"] for o in f["objects"]})
    first = max(base_ids, default=-1) + 1
    # Preserve model detection order across the extra run, so the first ten
    # reviewed IDs are not artificially grouped by class name.
    ordered_keys = sorted(keys, key=lambda key: (key[1], key[0]))
    mapping = {key: first + i for i, key in enumerate(ordered_keys)}
    for frame, additional in zip(merged["frames"], extra["frames"]):
        for obj in frame["objects"]:
            if obj["label"] != "drivable":
                raise ValueError("Base run must contain only drivable")
            obj["track_id"] = obj["native_id"]
        for obj in additional["objects"]:
            new = copy.deepcopy(obj)
            new["track_id"] = mapping[(obj["label"], obj["native_id"])]
            frame["objects"].append(new)
    merged["schema"] = "day20-sam3-video-v2"
    merged["track_ids"] = base_ids + list(mapping.values())
    merged["classes_attempted"] = sorted(SCOPE)
    merged["additional_run"] = {k: v for k, v in extra.items() if k not in ("frames", "source_files")}
    merged["conversion_notes"] = [n for n in base.get("conversion_notes", []) if not n.startswith("No lane/")] + extra.get("conversion_notes", [])
    merged["id_mapping"] = [{"label": "drivable", "native_id": n, "track_id": n} for n in base_ids] + [
        {"label": label, "native_id": native, "track_id": track_id}
        for (label, native), track_id in mapping.items()
    ]
    return merged


def convert(predictions: dict, team: str = "N15") -> tuple[str, dict]:
    """Keep model identity, all predicted frames, and explicit absence boundaries."""
    if predictions.get("schema") not in {"day20-sam3-video-v1", "day20-sam3-video-v2"}:
        raise ValueError("Unknown SAM3 prediction schema")
    if predictions.get("clip") != "VN08":
        raise ValueError("This run must use VN08")
    if (predictions.get("width"), predictions.get("height"), predictions.get("n_frames")) != (1280, 720, 20):
        raise ValueError("Expected 20 frames at 1280 x 720")
    frames = predictions["frames"]
    if [f["frame"] for f in frames] != list(range(20)):
        raise ValueError("Frame indices must be exactly 0..19, in order")
    sources = predictions["source_files"]
    if [s["name"] for s in sources] != [f"VN08_f{i:03}.jpg" for i in range(20)]:
        raise ValueError("Source image names do not match VN08")
    by_id: dict[int, Track] = {}
    conversion_warnings = []
    for frame in frames:
        seen = set()
        for obj in frame["objects"]:
            native = obj["native_id"]
            track_id = obj.get("track_id", native)
            if type(native) is not int or native < 0 or type(track_id) is not int or track_id < 0 or track_id in seen:
                raise ValueError("Invalid or duplicate model ID in one frame")
            seen.add(track_id)
            label, kind = obj["label"], obj["kind"]
            if label not in SCOPE or kind != LABELS[label]["type"]:
                raise ValueError("Model class or shape differs from the guideline/taxonomy")
            points = obj["points"]
            if len(points) < (3 if kind == "polygon" else 2) or (kind == "rectangle" and len(points) != 2):
                raise ValueError("Invalid number of shape vertices")
            for point in points:
                if len(point) != 2 or not all(type(v) in (int, float) and math.isfinite(v) for v in point):
                    raise ValueError("Invalid polygon coordinate")
                if not (0 <= point[0] < 1280 and 0 <= point[1] < 720):
                    raise ValueError("Polygon coordinate outside the source image")
            if kind == "rectangle" and (points[0][0] >= points[1][0] or points[0][1] >= points[1][1]):
                raise ValueError("Empty or inverted bounding box")
            track = by_id.setdefault(track_id, Track(track_id, label))
            if track.label != label:
                raise ValueError("A global track ID changed label")
            # Unknown/other when allowed; otherwise a taxonomy default, never a model-inferred fact.
            attrs = {}
            for name, (values, _) in LABELS[label]["attributes"].items():
                attrs[name] = "unknown" if "unknown" in values else "other" if "other" in values else values[0]
            track.shapes[frame["frame"]] = Shape(kind, [tuple(p) for p in points], attrs)
            holes = obj.get("holes_not_represented", 0)
            pieces = obj.get("extra_components_not_represented", 0)
            if holes or pieces:
                conversion_warnings.append({"frame": frame["frame"], "native_id": native,
                                            "holes": holes, "extra_components": pieces})
    expected_ids = predictions.get("track_ids", predictions.get("native_track_ids"))
    if sorted(by_id) != sorted(expected_ids):
        raise ValueError("Declared model IDs do not match the frame predictions")
    if not by_id:
        raise ValueError("SAM3 returned zero tracks; do not import an empty result as a success")
    tracks = [by_id[native] for native in sorted(by_id)]
    video = Video("VN08", 1280, 720, 20, tracks)
    root = ET.fromstring(to_xml(video))
    task = root.find("meta/task")
    ET.SubElement(task, "start_frame").text = "0"
    ET.SubElement(task, "stop_frame").text = "19"
    ET.SubElement(task, "frame_filter").text = ""
    labels_node = ET.SubElement(task, "labels")
    for spec in cvat_labels():
        if spec["name"] not in SCOPE:
            continue
        label = ET.SubElement(labels_node, "label")
        for key in ("name", "color", "type"):
            ET.SubElement(label, key).text = spec[key]
        attrs = ET.SubElement(label, "attributes")
        for attr in spec["attributes"]:
            node = ET.SubElement(attrs, "attribute")
            for key in ("name", "mutable", "input_type", "default_value", "values"):
                value = attr[key]
                if isinstance(value, list):
                    value = "\n".join(value)
                elif isinstance(value, bool):
                    value = str(value).lower()
                ET.SubElement(node, key).text = str(value)
    for track in root.findall("track"):
        track.set("source", "auto")
    ET.indent(root)
    xml = '<?xml version="1.0" encoding="utf-8"?>\n' + ET.tostring(root, encoding="unicode") + "\n"
    roundtrip = parse_bytes(xml.encode("utf-8"), f"{team}_VN08_model.xml")
    expected = {(t.id, f) for t in tracks for f in t.shapes}
    actual = {(t.id, f) for t in roundtrip.tracks for f in t.shapes}
    if actual != expected:
        raise ValueError("XML conversion changed track identities or visible frames")
    return xml, {"clip": "VN08", "frames": 20, "tracks": len(tracks),
                 "track_frames": len(actual), "track_ids": sorted(by_id),
                 "tracks_per_class": {label: sum(t.label == label for t in tracks) for label in sorted(SCOPE)},
                 "classes_attempted": predictions.get("classes_attempted", ["drivable"]),
                 "geometry_conversion_warnings": conversion_warnings,
                 "status": "UNREVIEWED MACHINE PRELABEL"}


def prepare_review(path: Path) -> tuple[str, dict]:
    """Prepare a copy of this exact CVAT job's export, preserving all labels."""
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            names = [n for n in archive.namelist() if Path(n).name == "annotations.xml"]
            if len(names) != 1:
                raise ValueError("Expected exactly one annotations.xml in the CVAT export")
            data = archive.read(names[0])
    else:
        data = path.read_bytes()
    before = parse_bytes(data, path.name)
    root = ET.fromstring(data)
    meta = root.find("meta/job")
    expected_id = "137"
    if meta is None:
        meta = root.find("meta/task")
        expected_id = "62"
    if meta is None or meta.findtext("id") != expected_id:
        raise ValueError("Only exports of VN08 task 62 / job 137 are supported")
    if before.n_frames != 20 or (before.width, before.height) not in ((0, 0), (1280, 720)):
        raise ValueError("Unexpected VN08 frame count or dimensions")
    name = meta.find("name")
    if name is None:
        name = ET.SubElement(meta, "name")
    elif name.text not in (None, "", "VN08"):
        raise ValueError("CVAT export is not named VN08")
    name.text = "VN08"
    size = meta.find("original_size")
    if size is None:
        size = ET.SubElement(meta, "original_size")
        ET.SubElement(size, "width").text = "1280"
        ET.SubElement(size, "height").text = "720"
    for parent, field in list(private_metadata(root)):
        parent.remove(field)
    for field, filename in list(source_path_fields(root)):
        field.text = filename
    ET.indent(root)
    xml = '<?xml version="1.0" encoding="utf-8"?>\n' + ET.tostring(root, encoding="unicode") + "\n"
    after = parse_bytes(xml.encode("utf-8"), path.name)
    if before.tracks != after.tracks:
        raise ValueError("Preparing export unexpectedly changed annotations")
    if any(f < 0 or f >= 20 for t in after.tracks for f in t.shapes):
        raise ValueError("Annotation outside the 20-frame VN08 sequence")
    return xml, {"clip": "VN08", "frames": 20, "tracks": len(after.tracks),
                 "track_frames": after.track_frames(), "geometry_changed": False,
                 "status": "EXPORTED ANNOTATIONS; human review status not inferred"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--predictions", type=Path)
    inputs.add_argument("--review-export", type=Path)
    parser.add_argument("--extra-predictions", type=Path, help="Four-class SAM3 video run to merge with the drivable baseline")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.predictions:
        payload = json.loads(args.predictions.read_text(encoding="utf-8-sig"))
        if args.extra_predictions:
            extra = json.loads(args.extra_predictions.read_text(encoding="utf-8-sig"))
            payload = combine(payload, extra)
        xml, summary = convert(payload)
    else:
        if args.extra_predictions:
            parser.error("--extra-predictions requires --predictions")
        xml, summary = prepare_review(args.review_export)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    # A saved model baseline must never be overwritten by a later inference run.
    with args.out.open("x", encoding="utf-8", newline="\n") as output:
        output.write(xml)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("Saved:", args.out.resolve())


if __name__ == "__main__":
    main()
