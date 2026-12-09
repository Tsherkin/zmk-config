/*
 * Corne OLED / ZMK v0.3 / LVGL 8 - experimental status screen v1
 * 128x32 SSD1306, 4-pin I2C OLED.
 * Original example by OpenAI for this user's local Corne configuration.
 */
#include <stdio.h>
#include <stdint.h>

#include <zephyr/kernel.h>
#include <zephyr/sys/atomic.h>
#include <lvgl.h>

#include <zmk/event_manager.h>
#include <zmk/events/position_state_changed.h>
#include <zmk/display/status_screen.h>

static atomic_t key_count;
static atomic_t last_key_ms;
static lv_obj_t *face_label;
static uint8_t boot_frame;

/* The event handler never touches LVGL: UI changes stay on its timer thread. */
static int corne_oled_key_event(const zmk_event_t *event) {
    const struct zmk_position_state_changed *key = as_zmk_position_state_changed(event);
    if (key && key->state) {
        atomic_inc(&key_count);
        atomic_set(&last_key_ms, (atomic_val_t)k_uptime_get_32());
    }
    return ZMK_EV_EVENT_BUBBLE;
}

ZMK_LISTENER(corne_oled, corne_oled_key_event);
ZMK_SUBSCRIPTION(corne_oled, zmk_position_state_changed);

static void corne_oled_tick(lv_timer_t *timer) {
    ARG_UNUSED(timer);
    char text[88];

    if (boot_frame < 12) {
        /* Short boot splash, including an ASCII-art Arch-inspired mountain. */
        const unsigned int progress = (unsigned int)(boot_frame + 1) * 100U / 12U;
        snprintf(text, sizeof(text),
                 "     /\\         \n"
                 "    /  \\        \n"
                 "   /_/\\_\\       \n"
                 "ARCH BOOT %3u%%", progress);
        ++boot_frame;
    } else {
        uint32_t now = k_uptime_get_32();
        uint32_t then = (uint32_t)atomic_get(&last_key_ms);
        bool typing = ((uint32_t)(now - then) < 420U);
        bool blink = !typing && ((now / 2500U) % 2U == 1U) && ((now % 2500U) < 250U);
        const char *eyes = typing ? "^.^" : (blink ? "-.-" : "o.o");
        unsigned long count = (unsigned long)((uint32_t)atomic_get(&key_count) % 100000U);

        snprintf(text, sizeof(text),
                 " /\\_/\\  ARCH BTW\n"
                 "( %s )  CORNE R\n"
                 " > ^ <  %s\n"
                 "KEYS:%05lu ZMK", eyes, typing ? "TYPING!" : "  IDLE ", count);
    }

    lv_label_set_text(face_label, text);
}

/* Replaces the weak default screen function in ZMK's display/main.c. */
lv_obj_t *zmk_display_status_screen(void) {
    lv_obj_t *screen = lv_obj_create(NULL);
    lv_obj_clear_flag(screen, LV_OBJ_FLAG_SCROLLABLE);
    lv_obj_set_style_pad_all(screen, 0, LV_PART_MAIN);
    lv_obj_set_style_border_width(screen, 0, LV_PART_MAIN);
    lv_obj_set_style_radius(screen, 0, LV_PART_MAIN);
    lv_obj_set_style_bg_opa(screen, LV_OPA_COVER, LV_PART_MAIN);
    lv_obj_set_style_bg_color(screen, lv_color_black(), LV_PART_MAIN);

    face_label = lv_label_create(screen);
    lv_obj_set_pos(face_label, 0, 0);
    lv_obj_set_size(face_label, 128, 32);
    lv_obj_set_style_pad_all(face_label, 0, LV_PART_MAIN);
    lv_obj_set_style_text_color(face_label, lv_color_white(), LV_PART_MAIN);
    lv_obj_set_style_text_font(face_label, &lv_font_unscii_8, LV_PART_MAIN);
    lv_obj_set_style_text_line_space(face_label, 0, LV_PART_MAIN);
    lv_label_set_long_mode(face_label, LV_LABEL_LONG_CLIP);

    lv_timer_t *timer = lv_timer_create(corne_oled_tick, 150, NULL);
    corne_oled_tick(timer);
    return screen;
}
