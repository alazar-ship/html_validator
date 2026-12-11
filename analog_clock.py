import time
import turtle
screen=turtle.Screen()
screen.bgcolor("white")
screen.setup(width=600, height=740)
screen.title("analog clock")
screen.tracer(0)
face=turtle.Turtle()
face.hideturtle()
face.speed(0)
face.pensize(3)
hour_hand=turtle.Turtle()
hour_hand.hideturtle()
hour_hand.speed(0)
hour_hand.pensize(6)
minute_hand=turtle.Turtle()
minute_hand.hideturtle()
minute_hand.speed(0)
minute_hand.pensize(4)
second_hand=turtle.Turtle()
second_hand.hideturtle()
second_hand.speed(0)
second_hand.pensize(2)
second_hand.color("red")
digital_pen=turtle.Turtle()
digital_pen.hideturtle()
digital_pen.speed(0)
digital_pen.color("black")
data_pen=turtle.Turtle()
data_pen.hideturtle()
data_pen.speed(0)
data_pen.color("dimgray")
controls_pen=turtle.Turtle()
controls_pen.hideturtle()
controls_pen.speed(0)
controls_pen.color("gray")
def draw_clock_face(radius=200):
    face.penup()
    face.goto(0, -radius)
    face.pendown()
    face.pensize(3)
    face.circle(radius)
    for m in range(60):
        angle=90-m*6
        is_hour=m%5==0
        tick_length=20 if is_hour else 8
        face.penup()
        face.goto(0, 0)
        face.setheading(angle)
        face.forward(radius-tick_length)
        face.pendown()
        face.pensize(3 if is_hour else 1)
        face.forward(tick_length)
        face.pensize(3)
        for i in range(12):
            number=12 if i==0 else i
            angle=90-i*30
            face.penup()
            face.goto(0, 0)
            face.setheading(angle)
            face.forward(radius-42)
            x, y=face.position()
            face.goto(x, y-10)
            face.write(str(number), align="center", font=("arial", 16, "bold"))
            face.penup()
            face.goto(0,-8)
            face.color("blue")
            face.begin_fill()
            face.circle(8)
            face.end_fill()
def draw_hand(hand, angle, length):
    hand.clear()
    hand.penup()
    hand.goto(0,0)
    hand.setheading(angle)
    hand.pendown()
    hand.forward(length)
def draw_digital_time(now):
    time_str=time.strftime("%I:%M:%S %p", now)
    digital_pen.clear()
    digital_pen.penup()
    digital_pen.goto(0, -245)
    digital_pen.write(time_str, align="center", font=("consolas", 20, "bold")) 
def draw_data(now, tz_label):
    data_str=time.strftime("%A, %B %d, %Y", now)
    data_pen.clear()
    data_pen.penup()
    data_pen.goto(0, -275)
    data_pen.write(f"{data_str} ({tz_label})", align="center", font=("arial", 12, "normal"))
#pause/resume functionality    
paused=False
frozen_now=None
frozen_sec=None
def toggle_pause():
    global paused, frozen_now, frozen_sec
    if not paused:
        frozen_now=time.localtime()
        frozen_sec=time.time()% 60
        paused=True
    else:
        paused=False
        frozen_now=None
        frozen_sec=None       
#bind the spacebar to toggle pause/resume        
screen.listen()
screen.onkey(toggle_pause, "space")        
draw_clock_face(200)
timezones=[
    ("local",None),
    ("UTC +0",0),
    ("EST -5",-5),
    ("JST +9",9),
    ("EAT +3",3),
    ("PST -8",-8)
]
tz_index=0
def cycle_timezone():
    global tz_index
    tz_index=(tz_index+1)%len(timezones)
def get_zone_time():
    now_epoch=time.time()
    tz_label, offset_hours=timezones[tz_index]
    if offset_hours is None:
        dt=time.localtime(now_epoch)
    else:
        dt=time.gmtime(now_epoch+offset_hours*3600)
    return dt, tz_label
screen.listen()
screen.onkey(cycle_timezone, "t")
screen.onkey(cycle_timezone, "T")
def draw_controls():
    action="resume"if paused else "pause"
    controls_pen.clear()
    controls_pen.penup()
    controls_pen.goto(0, -310)
    controls_pen.write(f"SPACE to {action} | T to change timezone", align="center", font=("arial", 10, "normal"))
while True:
    #keep frozen time when paused, otherwise update to current time
    if paused and frozen_now is not None and frozen_sec is not None:
        now=frozen_now
        fractional_second=frozen_sec
        tz_label=timezones[tz_index]
    else:
        now, tz_label=get_zone_time()
        fractional_seconds=time.time()%60
    minutes=now.tm_min
    hours=now.tm_hour%12
    second_angle=90-fractional_seconds*6
    minute_angle=90-(minutes+fractional_seconds/60)*6
    hour_angle=90-(hours+minutes/60)*30
    draw_hand(hour_hand, hour_angle,100)
    draw_hand(minute_hand, minute_angle,150)
    draw_hand(second_hand, second_angle,175)
    draw_digital_time(now)
    draw_data(now, tz_label)
    draw_controls()
    screen.update()
    time.sleep(0.02)





