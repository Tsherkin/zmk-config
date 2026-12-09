/* 32x128 Yoko portrait, stored rotated for the 128x32 SSD1306 panel. */
#include <lvgl.h>
#include <zmk/display/status_screen.h>
#include "yoko_frames.h"

static lv_obj_t *yoko_img;
static uint8_t yoko_frame_index;

static void yoko_tick(lv_timer_t *timer) {
    yoko_frame_index = (yoko_frame_index + 1) % YOKO_FRAME_COUNT;
    lv_img_set_src(yoko_img, yoko_frames[yoko_frame_index]);
    lv_timer_set_period(timer, yoko_frame_ms[yoko_frame_index]);
}

lv_obj_t *zmk_display_status_screen(void) {
    lv_obj_t *screen = lv_obj_create(NULL);
    lv_obj_clear_flag(screen, LV_OBJ_FLAG_SCROLLABLE);
    lv_obj_set_style_bg_color(screen, lv_color_black(), LV_PART_MAIN);
    lv_obj_set_style_bg_opa(screen, LV_OPA_COVER, LV_PART_MAIN);
    lv_obj_set_style_border_width(screen, 0, LV_PART_MAIN);
    lv_obj_set_style_pad_all(screen, 0, LV_PART_MAIN);
    yoko_img = lv_img_create(screen);
    lv_img_set_src(yoko_img, yoko_frames[0]);
    lv_obj_align(yoko_img, LV_ALIGN_TOP_LEFT, 0, 0);
    yoko_frame_index = 0;
    lv_timer_create(yoko_tick, yoko_frame_ms[0], NULL);
    return screen;
}
