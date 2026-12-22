# Ackermann-Mobile-Robot

## Licensing & Attribution

- **Repository Code & Packages:** Licensed under the [MIT License](LICENSE) (`Copyright (c) 2026 alimohamedkhairy`)[cite: 8].
- **Third-Party Assets (`alonzy_ws/src/alonzy_description`):** URDF/mesh assets are adapted from [benmay100/slambot](https://github.com/benmay100/slambot) (`Copyright 2025 Ben May`), licensed under the [Apache License 2.0](alonzy_ws/src/alonzy_description/LICENSE) and modified for this Ackermann setup[cite: 4, 5, 7, 9].

Ackermann Mobile Robot project is implemented using ROS2 alongside Nav2, SLAM and OpenCV.
The primary Hardware Interface is Gazebo which means that the project will require some additional work to be used in real life.
I managed to make a self-explanatory diagram that explains the sequence of bringup launch file and how different components interact with each others.
Showing the topics, nodes and launches. I also made a gray area that add more details about the process of transforming URDF to SDF for Gazebo.
Some text will be blurry, so I am putting the link here for clearer visual.
https://canva.link/o4ofzk38kycp0vw

<img width="1920" height="1080" alt="diagram" src="https://github.com/user-attachments/assets/dd633c27-3ec0-4fa4-8d0c-05f9363ea2b4" />

<img width="807" height="683" alt="image" src="https://github.com/user-attachments/assets/b0ed8068-b274-4554-8188-5f91fa8b31db" />

<img width="534" height="685" alt="image" src="https://github.com/user-attachments/assets/22b72d69-cba3-4dc7-80b4-5e43cd64f778" />

This screenshot is for testing LiDAR's range condition. Since I only want the camera to decode QR and scan it when it's close enough to the QR sign.
<img width="1122" height="688" alt="image" src="https://github.com/user-attachments/assets/c05c0c7d-240a-4b4c-b14a-3375b6f96fc6" />

<img width="492" height="551" alt="image" src="https://github.com/user-attachments/assets/490628a8-fbd6-42d3-ad8c-8c9bf2d23637" />

<img width="684" height="657" alt="image" src="https://github.com/user-attachments/assets/07d48e46-fff8-481d-8047-9c10a0b0525c" />

<img width="1164" height="682" alt="image" src="https://github.com/user-attachments/assets/404c1095-2c93-4943-b0d7-f2e575f4379b" />

I put a demonstration video next to alonzy_ws folder to show the operation of the robot.
If you have any feedback, don't hesitate to let me know by sending an email.
