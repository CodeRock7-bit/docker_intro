
## Task 1: Single Image Build & Run (`my_dockerT1`)

### Steps to Run:
1. Put all the project files into the same folder.
2. Open your terminal in that folder and **build the image**:
   docker build -t robot_info:1.0 .
3. **Run the container** (the `--rm` flag ensures it cleans up after itself):
   docker run --rm robot_info:1.0
4. The terminal will generate and display the output.

---

## Task 2: Multi-Container Orchestration (`my_dockerT2`)
**Goal:** Spin up a continuous logging and sensor environment using Docker Compose.

### Steps to Run:
1. Ensure the `logger`, `sensor`, and your `docker-compose.yml` file are all in the same folder.
2. **Launch the environment**:
   docker compose up
3. The terminal will stream the output continuously.
4. To stop the process, press **`Ctrl + C`**.

---

## Task 3: ROS 2 Humble Communication (`my_dockerT3`)
**Goal:** Establish local communication between ROS 2 Talker and Listener nodes across separate containers.

### The Standard Approach (Manual)
1. Pull the official ROS 2 image:
   docker pull ros:humble
2. Start the **Talker** container using the host network, source ROS 2, and run the C++ talker:
   docker run -it --network host ros:humble
   # Inside container:
   source /opt/ros/humble/setup.bash
   ros2 run demo_nodes_cpp talker
3. Open a second terminal and start the **Listener** container with the same settings:
   docker run -it --network host ros:humble
   # Inside container:
   source /opt/ros/humble/setup.bash
   ros2 run demo_nodes_py listener

### Optimization Note & Fixes
* **The Problem:** The standard approach requires reinstalling `demo_nodes` every single time the container runs. Furthermore, host devices frequently run into networking issues regarding `--localhost`.
* **Our Solution:** We created a custom `Dockerfile` that bakes the `demo_nodes` directly into the image. It also configures a modified local communication setup to completely bypass the localhost problem.
