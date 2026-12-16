EXTRAKEY_ENABLE = yes
MOUSEKEY_ENABLE = yes
TAP_DANCE_ENABLE = no
COMBO_ENABLE = yes
WPM_ENABLE = yes
OS_DETECTION_ENABLE = yes
CAPS_WORD_ENABLE = yes
LTO_ENABLE = yes

# Plain QMK OLED driver: the holykeebs OLED code is replaced by our oled.c.
OLED = stock
SRC += oled.c
