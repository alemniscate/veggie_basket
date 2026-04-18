import js
import random

CANVAS_W = 390
CARD_W = CANVAS_W // 3
CARD_H = CARD_W + 20
MEMORY_TIME = 3000
GOAL_PRICE = 1000

price_list = []
veggie_list = []
selected_list = []

#
# utils.py
#

def q(query):
    return js.document.querySelector(query)

def q_text(query, text):
    q(query).innerText = text
    
def set_timeout(f, ms):
    return js.setTimeout(f, ms)

def list_shuffle(list):
    for i in range(len(list) - 1, 0, -1):
        j = random.randint(0, i)
        list[i], list[j] = list[j], list[i]      
        
#
# main.py
#

def game_start(e):
    global price_list
    
    q("#start-button").disabled = True
    q("#checkout-area").style.display = "none"
    price_list = list(range(300, 300 + 9 * 50, 50))
    list_shuffle(price_list)
    draw_price_list(price_list)
    q_text("#info", f"{int(MEMORY_TIME / 1000)}秒で価格を覚えてね")
    set_timeout(shopping_turn, MEMORY_TIME)
    
def shopping_turn():
    global veggie_list, selected_list
    
    veggie_list = [random.randint(0, 8) for _ in range(9)]
    selected_list = [False] * 9
    draw_veggie_list(veggie_list, ["???"] * 9, selected_list)
    q_text("#info", f"合計{GOAL_PRICE}になるように野菜を選んで！")
    q("#checkout-area").style.display = "block"
    
def checkout(event):
    global selected_list
    
    total = 0
    for i in range(9):
        if selected_list[i]:
            total += price_list[veggie_list[i]]
    if total == GOAL_PRICE:
        q_text("#info", f"素晴らしい！合計はピッタリ{GOAL_PRICE}円でした！")
    elif total > GOAL_PRICE:
        q_text("#info", f"残念。合計は{total}円で予算をオーバーしました！")
    elif total > (GOAL_PRICE - 100):
        q_text("#info", f"合格！合計は{total}円で、ほぼ{GOAL_PRICE}円でした！")
    else:
        q_text("#info", f"残念。合計は{total}円でした。もっと買えたのに...")
    
    q("#start-button").disabled = False
    q("#checkout-area").style.display = "none"
    draw_veggie_list(veggie_list, [price_list[i] for i in veggie_list], selected_list)
    selected_list = []
    
#
# draw.py
#

canvas = q("#canvas")
ctx = canvas.getContext("2d")

images = []
image_load_count = 0

def load_images():

    def on_image_load(e):
        global image_load_count
        image_load_count = image_load_count + 1
        if image_load_count == 9:
            q("#start-button").disabled = False
            
    for i in range(1, 9 + 1):
        img = js.Image.new()
        images.append(img)
        img.addEventListener("load", on_image_load)
        img.src = f"./images/card{i}.png"
        
load_images()

def draw_veggie_list(veggie_list, price_list, selected_list):
    ctx.clearRect(0, 0, canvas.width, canvas.height)
    for row in range(3):
        for col in range(3):
            x = col * CARD_W
            y = row * CARD_H
            id = row * 3 + col
            image = images[veggie_list[id]]
            ctx.drawImage(image, 0, 0, image.width, image.height, x, y, CARD_W, CARD_W)
            price = price_list[id]
            ctx.font = "16px 'Arial'"
            ctx.fillStyle = "black"
            ctx.fillText(f"{price}円", x + 40, y + CARD_W + 15)
            if selected_list[id]:
                ctx.lineWidth = 3
                ctx.strokeStyle = "navy"
                ctx.strokeRect(x + 3, y + 3, CARD_W - 6, CARD_W - 6)
                
def draw_price_list(price_list):
    draw_veggie_list(list(range(9)), price_list, [False] * 9) 
    
#
# click.py
#

def on_canvas_click(event):
    if len(selected_list) == 0:
        return
    
    rect = canvas.getBoundingClientRect()
    x = int(event.clientX - rect.left)
    y = int(event.clientY - rect.top)
    
    gx, gy = int(x // CARD_W), int(y // CARD_H)
    if gx < 0 or gx >= 3 or gy < 0 or gy >= 3:
        return
    
    selected_id = gy * 3 + gx
    selected_list[selected_id] = not selected_list[selected_id]
    draw_veggie_list(veggie_list, ["???"] * 9, selected_list)
    
q("#canvas").addEventListener("click", on_canvas_click)