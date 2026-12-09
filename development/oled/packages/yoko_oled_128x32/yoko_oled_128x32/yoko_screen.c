/* Original full-screen Yoko-inspired OLED animation for ZMK 0.3 / LVGL 8 */
#include <lvgl.h>
#include <zmk/display/status_screen.h>
#include "yoko_frames.h"

static lv_obj_t *yoko_image;
static uint8_t next_frame = 0;

static void yoko_tick(lv_timer_t *timer) {
    (void)timer;
    lv_img_set_src(yoko_image, yoko_frames[next_frame]);
    next_frame = (next_frame + 1) % (sizeof(yoko_frames) / sizeof(yoko_frames[0]));
}

lv_obj_t *zmk_display_status_screen(void) {
    lv_obj_t *screen = lv_obj_create(NULL);
    lv_obj_clear_flag(screen, LV_OBJ_FLAG_SCROLLABLE);
    lv_obj_set_style_bg_color(screen, lv_color_black(), LV_PART_MAIN);
    lv_obj_set_style_bg_opa(screen, LV_OPA_COVER, LV_PART_MAIN);
    lv_obj_set_style_border_width(screen, 0, LV_PART_MAIN);
    lv_obj_set_style_pad_all(screen, 0, LV_PART_MAIN);
    yoko_image = lv_img_create(screen);
    lv_img_set_src(yoko_image, yoko_frames[0]);
    lv_obj_align(yoko_image, LV_ALIGN_TOP_LEFT, 0, 0);
    lv_timer_create(yoko_tick, 350, NULL);
    return screen;
}
