# Multi-Sensor Color Mapping and Indoor Object Detection

Research portfolio companion for Yehao Fang's 2025 undergraduate thesis at Beijing Institute of Technology.

## Overview

The project integrates LiDAR, inertial, and RGB observations to reconstruct indoor scenes and evaluate object detection in images and point clouds.

| Stage | Project work |
| --- | --- |
| Sensor setup | Calibrate the camera and LiDAR–camera extrinsics, then configure the ROS topics for recorded observations. |
| Color mapping | Adapt R3LIVE to the sensor setup and generate colored point clouds from indoor recordings. |
| Image perception | Deploy YOLOv5 ONNX detection and instance segmentation with C++ and OpenCV DNN in the image processing pipeline. |
| Point-cloud detection | Evaluate TR3D on indoor point clouds and inspect predictions and failure cases involving reflective surfaces and distorted measurements. |

The thesis describes cross-checking 2D and 3D detections. The archived code provides a ROS image inference entry point and a separate TR3D inference entry point. See [reproduction notes](REPRODUCIBILITY.md) for the workflow.

## Upstream projects

- [R3LIVE](https://github.com/hku-mars/r3live) provides the LiDAR–inertial–visual mapping framework.
- [TR3D](https://github.com/SamsungLabs/tr3d) provides the indoor point-cloud detector.
- [YOLOv5](https://github.com/ultralytics/yolov5) provides the image model family.
