# Local setup (legacy Jetson environment)

The historical target is an NVIDIA Jetson Nano with JetPack 4.5. This is not a portable modern TensorRT project. The scripts use older API calls including the UFF parser and scikit-learn's removed linear_assignment_ module. A compatible JetPack environment and Python stack are required. No installation or GPU execution was performed in the portfolio review.

## 1. Prerequisites

- Jetson Nano with the original JetPack 4.5 environment, CUDA and TensorRT.
- USB camera (device 0), graphical session for OpenCV output.
- Python environment compatible with OpenCV, NumPy, PyCUDA, TensorRT, FilterPy, Numba and the historical scikit-learn linear_assignment_ API.
- For building an engine: TensorFlow frozen SSD MobileNetV1 COCO graph, graphsurgeon and UFF.
- TensorRT releases below 7 require the matching FlattenConcat plugin library. Do not copy random or untrusted shared libraries to the device.

The original installer scripts pin old packages and use elevated privileges/system modifications. They are retained for historical reference, not recommended for automatic execution on a current machine. Review their contents and use an isolated compatible device before installing dependencies. Reference: [NVIDIA JetPack 4.5](https://developer.nvidia.com/embedded/jetpack-sdk-45-archive).

## 2. Supply the model and engine

This package deliberately excludes the original binary model and compiled plugin. If you have the original authorized archive, the pre-trained model expected by the supplied build script is:

- `ssd/ssd_mobilenet_v1_coco.pb`

Use an authorized compatible model, then, from the repository root, build on the target device:

```bash
cd ssd
python3 build_engine.py ssd_mobilenet_v1_coco
cd ..
```

The script generates `ssd/ssd_mobilenet_v1_coco.uff` and `ssd/TRT_ssd_mobilenet_v1_coco.bin`. It enables FP16 mode and uses the legacy TensorRT network and UFF APIs. A serialized TensorRT engine must be compatible with the target GPU and software stack; a rebuild is preferable to assuming that an engine from a different device is portable.

## 3. Run the application

From the repository root on the configured Jetson device:

```bash
python3 usbcam_tracking.py
```

This is the audience-analytics implementation. The original MIPI camera path remains available as a separate base tracking implementation, but it does not contain the USB audience analytics extensions:

```bash
python3 mipicam_tracking.py
```

The three files under `variants/` preserve alternative USB versions. Run them from the repository root with its imports available; for example, in a shell on the configured Linux device:

```bash
PYTHONPATH=. python3 variants/MoverLimiteDeteccion.py
```

## 4. Suggested smoke test

Use only a camera scene you are authorized to capture.

1. Verify the USB camera opens and TensorRT deserializes the engine.
2. Check person detection and tracking overlays with a consenting test participant.
3. Check the horizontal line and confirm an entry crossing updates the counter.
4. Keep a person in view for at least two seconds; inspect the audience count.
5. Press q to exit. Open the locally created `vistos_anuncios.json` and check its session record.
6. Restart to verify cumulative persistence, then test exits, occlusion and tracker expiry.

These are proposed checks, not observed results. Existing source has a potential stale-track issue: the removal check is placed inside creation of new trackers rather than being applied to all existing tracks. The current duration metric can therefore overcount; validate before treating it as reliable analytics.
