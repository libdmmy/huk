from pyray import *

def on_draw():
  text = 'yoy'
  pad = 10
  w = get_screen_width()
  h = get_screen_height()
  r = 100

  draw_rectangle(pad, pad, w - (pad * 2), h - (pad * 2), Color(40, 40, 40, 255))
  draw_text(text, pad + 5, pad + 5, 9, WHITE)
  draw_circle(pad + 5 + r, pad + 5 + r, r, RED)

def main() -> None:
  init_window(640, 480, 'huk-previewer')
  set_target_fps(60)

  while not window_should_close():
    begin_drawing()
    clear_background(BLACK)
    on_draw()
    end_drawing()
  close_window()
