# Reproduction notes

The historical mapping workspace includes a ROS 1 catkin package, a bag launch file, sensor configuration, and image inference integrated into the visual processing chain.

| Workflow | Inputs and checks |
| --- | --- |
| Color mapping | Build the ROS workspace, configure topics and calibration, and replay a compatible recording with the R3LIVE bag launch. Check RGB registration in the exported cloud. |
| Image inference | Set ONNX model and class file paths in the configuration. Check bounding boxes and instance masks on a test image. |
| Point-cloud inference | Use TR3D's point cloud demo with a matching configuration and checkpoint. Verify feature order and coordinate conventions before running inference. |
| Release assets | Add a redistributable sample after checking provenance and sensor calibration metadata. The candidate currently contains documentation and upstream links. |

Track source and asset terms independently. R3LIVE identifies GPLv2 for its upstream source, and the archived TR3D license is CC BY-NC 4.0. Record the tested upstream revisions when a portable demo is verified.
