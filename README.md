# AEDETR: Mosquito Breeding Site Detection for fAIr

AEDETR detects tires, waste and water tanks as potential mosquito breeding sites in RGB aerial and UAV imagery. It is an
[RF-DETR](https://arxiv.org/abs/2511.09554) Medium detector for HOTOSM's [fAIr](https://github.com/hotosm/fAIr) platform
and supports local authorities in planning mosquito control. This repository holds the checkpoint
(`checkpoints/aedetr_medium.pth`) and its ONNX export (`checkpoints/aedetr_medium.onnx`).

| Property | Value |
| --- | --- |
| Classes | `0` tires, `1` waste (piles, not single objects), `2` water tank |
| Input | RGB image of 640 × 640 pixels, ImageNet normalization |
| Image scale | 2 × 2 web map tiles of zoom level 22, about 19 m wide at the equator |
| Raw ONNX output | 300 boxes per image (`dets`) and their class logits (`labels`) |
| Parameters | 33.5 million |

## Training data

The model started from the COCO checkpoint of RF-DETR Medium. The dataset covers 118
[OpenAerialMap](https://openaerialmap.org/) scenes in all seven World Bank regions, with 2,276 tire, 3,986 waste and
2,028 water tank labels. The checkpoint was trained on 92 of the scenes, and the other 26 were held out for validation,
each at least 5 km away from the training scenes.

## Limitations

- AEDETR recognizes objects by their appearance and cannot tell whether they hold water. A person should verify the
  detections.
- People, street stalls, rooftops and similar objects may be detected as waste.
- What counts as waste differs between regions, and few scenes come from the Middle East and South Asia. Fine-tune the
  model with local labels where the imagery or the objects differ from the training data.

## ONNX export

The checkpoints are stored with [Git LFS](https://git-lfs.com/). With [uv](https://docs.astral.sh/uv/) installed, this
command writes the ONNX file next to the checkpoint:

```bash
uv run export_onnx.py checkpoints/aedetr_medium.pth
```

## License

[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
