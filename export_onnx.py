"""Export an AEDETR checkpoint to ONNX, next to the checkpoint."""

import sys
import tempfile
from pathlib import Path

import onnx
from rfdetr import RFDETRMedium

checkpoint = Path(sys.argv[1])
onnx_file = checkpoint.with_suffix(".onnx")

model = RFDETRMedium(pretrain_weights=checkpoint, num_classes=3, resolution=640, device="cpu")
exported = model.export(output_dir=tempfile.mkdtemp(), dynamic_batch=True, verbose=False)
onnx.checker.check_model(exported)
onnx_file.write_bytes(exported.read_bytes())
print(f"Saved {onnx_file}")
