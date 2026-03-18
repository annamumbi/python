distance_to_obstacle=15
if distance_to_obstacle<20:
    print("path clear.continue moving")
    print("obstacle detected!stop robot")
    distance=50
    while distance>10:
        print("Robot moving forward,distance:",distance)
        distance-=10
        print("obstacle too close!stop.")
   