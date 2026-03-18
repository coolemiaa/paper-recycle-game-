import pgzrun
import random
WIDTH=800
HEIGHT=850
FINAL_LEVEL=6
START_SPEED=10
CENTER=(400,425)
ITEMS=['bag', 'battery','bottle','chips']
gameover=False
gamecomplete=False
current=1
items=[]
animations=[]
def draw():
    global gameover,gamecomplete,current,items
    screen.clear()
    screen.fill((0,255,255))
    if gameover:
       screen.draw.text('game over!',fontsize=60,center=CENTER,color='white')
    elif gamecomplete:
        screen.draw.text('you won!',fontsize=60,center=CENTER,color='white')
    else:
        for i in items:
            i.draw()
def update():
    global items
    if len(items)==0:
        items=make_items(current)
    
def get_option_to_create(extraitems):
    items_to_create=['paper']
    for i in range(extraitems):
        item=random.choice(ITEMS)
        items_to_create.append(item)
    return items_to_create
def create_items(items_to_create):
    new=[]
    for i in items_to_create:
        item=Actor(i)
        new.append(item)
    return new 
def layout_items(items_to_layout):
    gaps=len(items_to_layout)+1
    gapsize=WIDTH/gaps
    random.shuffle(items_to_layout)
    for i,j in enumerate(items_to_layout):
        new_pos=(i+1)*gapsize
        j.x=new_pos
def animation(items_to_animate):
    global animations
    for i in items_to_animate:
        duration=START_SPEED-current
        i.anchor=('center','bottom')
        animate_items=animate(i,duration=duration,on_finished=game_over,y=HEIGHT)
        animations.append(animate_items)
def game_over():
    global gameover
    gameover=True
def game_complete():
    global current,items,animations,gamecomplete
    stop_animations(animations)
    if current==FINAL_LEVEL:
        gamecomplete=True
    else:
        current=current+1
        items=[]
        animations=[]
def stop_animations(animations_to_stop):
    for i in animations_to_stop:
        if i.running:
            i.stop()
def make_items(extraitems):
    items_to_create=get_option_to_create(extraitems)
    new=create_items(items_to_create)
    layout_items(new)
    animation(new)
    return new
def on_mouse_down(pos):
    global items,current
    for i in items:
        if i.collidepoint(pos):
            if 'paper' in i.image:
                game_complete()
            else:
                game_over()
pgzrun.go()































        
           
