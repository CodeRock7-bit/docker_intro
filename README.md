my_dockerT1 : 
            1) Put all the files in the same folder.
            2) Build the image: docker build -t robot_info:1.0 .
            3) Run it -->  docker run --rm robot_info:1.0
            4) It will generate the output.

my_dockerT2:
            1) Put the logger, sensor and the yaml file in the same folder.
            2) Run it --> docker compose up
            3) Terminal will give the output endlessly.
            4) To stop the process press Ctrl+c.

my_dockerT3:
            1) Pull the official ros:humble image.
            2) Start a container with --network host.
            3) Inside: source ROS 2, then run ros2 run demo_nodes_cpp talker in one terminal.
            4) Open a second container with the same settings and run ros2 run demo_nodes_py listener.

          NOTE: We need to install the demo_nodes everytime we run the containers. 
                On my device I faced issues regarding the --localhost.

                So, I created a dockerfile to generate the two containers with the demo_nodes installed and a different local comm. to bypass the localhost problem.
