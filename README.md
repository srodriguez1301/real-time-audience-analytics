# Real-Time Computer Vision & Audience Analytics

**NVIDIA Jetson Nano | CUDA | TensorRT | Python | OpenCV**

An academic team project exploring GPU-accelerated person detection, multi-object tracking and audience analytics on an embedded edge device. The project extends an existing Jetson people-counting implementation with changes to the counting region, entry-only analytics and session-level statistics.

## Project overview

The system captures camera frames and uses a pre-trained MobileNetV1-SSD model to detect people. TensorRT runs inference on the GPU, while the CPU tracks detections and calculates counting metrics. The USB-camera application overlays tracking IDs, bounding boxes and counters on the video stream.

The audience analytics prototype considers a track to be a potential viewer once its tracking ID has existed for at least two seconds. Counts and session timestamps are stored locally in JSON. This is a dwell-time proxy, not a measure of gaze, attention, identity, or age.

## Architecture

```mermaid
flowchart TD
    CAM["USB camera"] --> CAP["Capture and resize - OpenCV"]
    subgraph WORKER["Inference worker thread"]
        CAP --> PRE["Preprocess - 300 x 300 input"]
        PRE --> COPY["PyCUDA - GPU buffers"]
        COPY --> GPU["MobileNetV1-SSD - TensorRT inference"]
        GPU --> POST["Person detection filtering"]
    end
    POST --> SYNC["Shared frame and detections - threading.Condition"]
    subgraph MAIN["Main CPU thread"]
        SYNC --> TRACK["SORT - Kalman filter and IoU association"]
        TRACK --> COUNT["Virtual line and entry count"]
        TRACK --> DWELL["Track-duration threshold - 2 seconds"]
        COUNT --> UI["OpenCV overlays"]
        DWELL --> UI
        DWELL --> JSON["Local JSON - session and cumulative counts"]
    end
```

The inference worker performs camera capture, CPU preprocessing and GPU inference. The main thread receives detection results through a condition variable, updates tracks and renders analytics. The detector input remains 300 × 300 pixels; the audience-analytics version first resizes camera frames to 500 × 500 before detector preprocessing.

## Main features

| Feature | Implementation |
| --- | --- |
| Object detection | Pre-trained MobileNetV1-SSD, TensorRT, PyCUDA |
| Multi-object tracking | SORT, Kalman filter, IoU-based assignment |
| Virtual counting region | Horizontal line at 28% of the frame height in the audience-analytics version |
| Audience analytics | Two-second tracking-duration threshold, per-run IDs and cumulative counters |
| Persistence | JSON session records with counts and timestamps |
| Visualization | Bounding boxes, track IDs, entry count and audience statistics using OpenCV |

## Development snapshots

The supplied project contains four snapshots of the USB-camera implementation. The archive labelled `master` contains the richest audience-analytics functionality; the later-dated detection branch contains a different counting version rather than those analytics.

| Snapshot | Distinguishing behavior |
| --- | --- |
| Detection/display | Displays tracked people and entry/exit counts with a centered line |
| Entry-only | Disables exit counting and the corresponding overlay |
| Adjusted detection line | Moves the line to 28% of the image height and keeps entry/exit counters |
| Audience analytics | Combines the adjusted line with entry counting, sequential track IDs, a dwell-time threshold and JSON session statistics |

## Technology stack

- **Edge computing:** NVIDIA Jetson Nano, JetPack 4.5 (original target).
- **GPU inference:** CUDA, PyCUDA, TensorRT, pre-trained MobileNetV1-SSD.
- **Computer vision:** OpenCV, SORT, Kalman filters, IoU and linear assignment.
- **Data processing:** Python, NumPy, Numba, FilterPy, scikit-learn, JSON.
- **Concurrency:** Python threading and condition-variable synchronization.

## Academic context and attribution

This is a team laboratory project completed during the Computer Engineering degree at the University of Castilla-La Mancha (UCLM), academic year 2025–2026. Sandra Rodríguez participated in the project as one of four team members. The feature descriptions above refer to the team's implementation, not a claim that one person wrote every component.

The team adapted existing work. Original references:

- [JardinRyu — Jetson Nano People Counting](https://github.com/JardinRyu/Jetson_Nano_People_Counting)
- [Alex Bewley and contributors — SORT](https://github.com/abewley/sort)
- [JK Jung and contributors — TensorRT demos](https://github.com/jkjung-avt/tensorrt_demos)

The underlying detector and tracking algorithms are not original inventions of the student team. A technical portfolio overview can be shared separately from the source; redistribution of the academic code, upstream components and model artifacts is subject to their respective permissions and license requirements.

## Validation and limitations

This overview is based on static review of the submitted source and academic material, not a new hardware benchmark. The original implementation targets an older JetPack/TensorRT stack. Current hardware compatibility, frame rate, detection accuracy, counting accuracy and full camera execution have not been independently validated during portfolio preparation.

The prototype uses track IDs, not biometric identification. Track expiry and sustained detection need further validation; occlusion and ID changes can affect counts. The two-second metric is an approximation of potential exposure, not proof that someone viewed an advertisement. No age-estimation model was found.

Only aggregate metrics and session timestamps are stored by the audience-analytics module; no claim is made that this alone ensures privacy or compliance. Camera deployments should be designed and tested with the appropriate permissions and privacy safeguards.

## Local source archive

For authorized private review, see [SETUP.md](docs/SETUP.md) for the legacy environment, required external artifacts and smoke-test procedure, and [REVIEW.md](docs/REVIEW.md) for the changes, provenance and validation results. This source package excludes models, compiled plugins, camera footage and academic attachments.
