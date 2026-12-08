# ROS 1 replay checklist

- Rebuild the historical R3LIVE workspace under ROS 1 and catkin on Linux.
- Select a compatible scene bag and supply its matching camera intrinsics and LiDAR–camera extrinsics.
- The archived launch expects point cloud, IMU, and RGB topics at /laser_cloud_flat, /livox/imu, and /hikrobot_camera/rgb. Remap the bag topics when required and check message types.
- Set the ONNX model and class-list paths in the image configuration before launching the VIO node.
- Run TR3D separately with an input cloud and checkpoint compatible with the selected configuration.

The portable Python demo illustrates translation, frame registration, deduplication and coloured PLY export. It uses synthetic observations and does not run ROS, SLAM or object detection.
