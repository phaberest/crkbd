#include QMK_KEYBOARD_H
#include "trackpoint.h"

// Drift comes as sparse +-1 counts, a push as a burst: motion passes only once
// TP_DRIFT_WAKE_COUNTS arrive within TP_DRIFT_WAKE_MS, and keeps passing until
// the stick has been still for TP_DRIFT_IDLE_MS.
#ifndef TP_DRIFT_WAKE_COUNTS
#    define TP_DRIFT_WAKE_COUNTS 4
#endif
#ifndef TP_DRIFT_WAKE_MS
#    define TP_DRIFT_WAKE_MS 50
#endif
#ifndef TP_DRIFT_IDLE_MS
#    define TP_DRIFT_IDLE_MS 200
#endif

void drift_detection(report_mouse_t *report) {
    static bool     moving        = false;
    static uint32_t last_motion   = 0;
    static uint32_t window_start  = 0;
    static uint32_t window_counts = 0;

    uint32_t now    = timer_read32();
    uint32_t counts = abs(report->x) + abs(report->y);

    if (moving && now - last_motion > TP_DRIFT_IDLE_MS) {
        moving = false;
    }
    if (counts == 0) {
        return;
    }
    if (!moving) {
        if (now - window_start > TP_DRIFT_WAKE_MS) {
            window_start  = now;
            window_counts = 0;
        }
        window_counts += counts;
        if (window_counts < TP_DRIFT_WAKE_COUNTS) {
            report->x = 0;
            report->y = 0;
            return;
        }
        moving = true;
    }
    last_motion = now;
}
