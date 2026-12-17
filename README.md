# Phaberest's Corne Keyboard Configuration

This is my custom QMK firmware configuration for the holykeebs Corne (CRKBD) keyboard with a trackpoint. This configuration features dual-layout support (QWERTY/Colemak-DH), extensive combos, OLED displays, and a unique bitwise function key input system.

![Keymap Layout](keyboards/holykeebs/corne/keymaps/phaberest/keymap.svg)

📖 **[View complete keymap documentation →](keyboards/holykeebs/corne/keymaps/phaberest/keymaps_corne.pdf)**

## ✨ Features

### 🎯 Dual Layout Support
- **QWERTY** (Layer 0) - Traditional layout
- **Colemak-DH** (Layer 1) - Optimized for finger rolling and hand alternation
- Persistent layout switching with EEPROM storage
- Layout-aware combo system

### ⚡ Advanced Input Methods
- **Comprehensive Combos** for symbols, brackets, and special characters - mapped to equivalent key positions on both layouts
- **Bitwise Function Keys** - Use left home row to input F1-F24 via binary combinations
- **Gaming Layer** with chat mode for seamless gaming/typing transitions
- **Mouse Layer** on the held ESC key
- **OS-aware copy/paste** (Cmd or Ctrl depending on the detected OS) and macOS screen capture keys

### 🖥️ OLED Displays
- Active layer icon, modifier status (GUI, Alt, Ctrl, Shift) and the base layout
  letter: **Q** (QWERTY), **C** (Colemak-DH) or **G** (gaming)
- My Oh My Bugs logo while the mouse layer is on

## 🔧 Building

This keymap lives in a [QMK External Userspace](https://docs.qmk.fm/newbs_external_userspace)
forked from [holykeebs/qmk-userspace](https://github.com/holykeebs/qmk-userspace),
and builds against [holykeebs/qmk_firmware](https://github.com/holykeebs/qmk_firmware)
(`hk-master`), included as the `qmk_firmware` submodule:

```bash
git submodule update --init --recursive --depth 1
```

```bash
# from the repo root
./build.sh
```

The build outputs `holykeebs_corne_phaberest.uf2` in the repo root, ready
for flashing. Set `QMK_FIRMWARE` to use a firmware checkout somewhere else.

To update, run `git submodule update --remote --depth 1 qmk_firmware` and merge
[holykeebs/qmk-userspace](https://github.com/holykeebs/qmk-userspace) `hk-master`.

## 🎹 Layer Overview

### Layer 0: QWERTY Base
```
┌─────┬─────┬─────┬─────┬─────┬─────┐     ┌─────┬─────┬─────┬─────┬─────┬─────┐
│ GRV │  Q  │  W  │  E  │  R  │  T  │     │  Y  │  U  │  I  │  O  │  P  │BSPC │
├─────┼─────┼─────┼─────┼─────┼─────┤     ├─────┼─────┼─────┼─────┼─────┼─────┤
│ESC/6│  A  │  S  │  D  │  F  │  G  │     │  H  │  J  │  K  │  L  │ ; : │ ' " │
├─────┼─────┼─────┼─────┼─────┼─────┤     ├─────┼─────┼─────┼─────┼─────┼─────┤
│LSFT │  Z  │  X  │  C  │  V  │  B  │     │  N  │  M  │ , < │ . > │ / ? │RSFT │
└─────┴─────┴─────┼─────┼─────┼─────┤     ├─────┼─────┼─────┼─────┴─────┴─────┘
                  │LALT │TAB/2│SPC/3│     │ENT/⇧│LGUI │RCTL │
                  └─────┴─────┴─────┘     └─────┴─────┴─────┘
```

`ENT/⇧` turns into Shift as soon as another key is pressed while it is held,
so a fast roll never sends Enter by mistake.

### Layer 1: Colemak-DH Base  
```
┌─────┬─────┬─────┬─────┬─────┬─────┐     ┌─────┬─────┬─────┬─────┬─────┬─────┐
│ GRV │  Q  │  W  │  F  │  P  │  B  │     │  J  │  L  │  U  │  Y  │ ; : │BSPC │
├─────┼─────┼─────┼─────┼─────┼─────┤     ├─────┼─────┼─────┼─────┼─────┼─────┤
│ESC/6│  A  │  R  │  S  │  T  │  G  │     │  M  │  N  │  E  │  I  │  O  │ ' " │
├─────┼─────┼─────┼─────┼─────┼─────┤     ├─────┼─────┼─────┼─────┼─────┼─────┤
│LSFT │  Z  │  X  │  C  │  D  │  V  │     │  K  │  H  │ , < │ . > │ / ? │RSFT │
└─────┴─────┴─────┼─────┼─────┼─────┤     ├─────┼─────┼─────┼─────┴─────┴─────┘
                  │LALT │TAB/2│SPC/3│     │ENT/⇧│LGUI │RCTL │
                  └─────┴─────┴─────┘     └─────┴─────┴─────┘
```

### Layer 2: Navigation/Media (hold TAB)
- Arrow keys, Home/End, Page Up/Down, Insert, word navigation (Alt+arrows)
- Media controls (previous/play/next, volume, mute, brightness)
- Print Screen, Scroll Lock, Pause
- Copy and paste (OS-aware: Cmd on macOS and iOS, Ctrl elsewhere)

### Layer 3: Numbers/Symbols (hold SPACE)
- Number pad on the right side, 0 on the right thumb
- Math operators around it: `-` `+` `=` `*` `/`
- Top left row: `%` `^` `€` `$` `=>`

### Layer 4: Function Keys (hold SPACE, then hold ENTER)
- **Innovative bitwise input system**
- Left home row keys act as binary bits: A(1) + S(2) + D(4) + F(8) + G(16)
- Examples: A+D = 1+4 = 5 = F5, S+F = 2+8 = 10 = F10
- Access to all F1-F24 function keys
- QWERTY/Colemak-DH toggle (top right) and gaming layer toggle (bottom right)
- macOS screen capture: desktop, area and screen recording (right index column)

### Layer 5: Gaming *(Work in Progress)*
- QWERTY with Tab, Shift and Ctrl on the left column, Esc and Space on the
  left thumb, Enter and Backspace on the right thumb
- Chat mode for quick typing during games
- Exit key in the bottom right corner

*Note: This layer is still being refined. First, I probably need to find time to actually game! 🎮*

### Layer 6: Mouse (hold ESC)
- Mouse movement and scroll wheel
- Mouse buttons on the right thumb
- Trackpoint precision (hold), drag-scroll (hold), auto mouse layer
  on/off and timeout, save trackpoint settings
- Soft reset (reboot) of the keyboard

### Layer 7: Auto mouse (trackpoint movement)
- Turned on by moving the trackpoint, off after 600 ms or on any other key
- Right thumb: left click, hold to scroll with the trackpoint, right click
- Every other key is transparent, so typing is never swallowed

## 🎯 Combo System

The keyboard features comprehensive combos that adapt to your current layout (QWERTY/Colemak-DH). Each combo is mapped to equivalent key positions on both layouts, so you learn one set of finger movements that work regardless of your active layout:

### Brackets & Parentheses
| Combo | QWERTY Keys | Colemak Keys | Output |
|-------|-------------|--------------|--------|
| `()` | D+F, J+K | S+T, N+E | ( ) |
| `[]` | E+R, U+I | F+P, L+U | [ ] |
| `{}` | C+V, M+, | C+D, H+, | { } |
| `<>` | W+E, I+O | W+F, U+Y | < > |

### Mathematical Operators
| Combo | QWERTY Keys | Colemak Keys | Output |
|-------|-------------|--------------|--------|
| Plus | R+U | P+L | + |
| Minus | V+M | D+H | - |
| Equal | F+J | T+N | = |
| Asterisk | E+I | F+U | * |
| Underscore | R+T | P+B | _ |

### Special Characters
| Combo | QWERTY Keys | Colemak Keys | Output |
|-------|-------------|--------------|--------|
| Tilde | A+S | A+R | ~ |
| Grave | S+D | R+S | ` |
| Exclamation | Y+U | J+L | ! |
| At symbol | H+J | M+N | @ |
| Hash | F+G | T+G | # |
| Dollar | S+L | R+I | $ |
| Percent | V+B | D+V | % |
| Caret | N+M | K+H | ^ |
| Ampersand | D+K | S+E | & |
| Backslash | K+L | E+I | \ |
| Pipe | L+; | I+O | \| |

### Emojis (macOS optimized)
| Combo | QWERTY Keys | Colemak Keys | Output |
|-------|-------------|--------------|--------|
| Hands | T+Y | B+J | 🙌🏼 |
| Laugh | G+H | G+M | 😂 |
| Heart | B+N | V+K | ❤️ |

*Note: Emoji combos use macOS emoji picker (Cmd+Ctrl+Space) and may need adjustment for other operating systems.*

### Utility Combos
| Combo | Keys | Action |
|-------|------|--------|
| Word Delete | 4+5 on the numbers layer, QWERTY only | Alt+Backspace |

## 🚀 Special Features

> **macOS Optimized**: Some features like emoji input and certain key combinations are specifically optimized for macOS. Adjustments may be needed for Windows or Linux.

### Layout Switching
- **Toggle Layout**: Access via Function layer to switch between QWERTY and Colemak-DH
- **Persistent Storage**: Your layout preference is saved to EEPROM
- **Smart Combos**: Combos automatically map to equivalent key positions on your active layout

### Bitwise Function Keys
The most unique feature - use binary combinations on the left home row:
- A = 1, S = 2, D = 4, F = 8, G = 16
- Hold combinations to generate F-keys: A+D = F5, S+F = F10, etc.
- Access all F1-F24 keys with simple finger combinations

*Idea brutally copied from [this excellent article](https://leanrada.com/notes/developing-bitwise-input-method/) - full credit to the original author!*

### Gaming Mode *(Work in Progress)*
- **Gaming Layer**: Optimized WASD layout
- **Chat Mode**: Seamlessly switch to typing mode during games, Enter takes
  you back to the gaming layer
- **Exit Key**: Easy return to normal layout

*This feature is still being refined - need to find time to actually game first! 🎮*

### Mouse Layer
- Hold ESC (left home row) for mouse movement, scroll wheel and buttons

- Moving the trackpoint turns on the auto mouse layer: clicks and
  drag-scroll on the right thumb, everything else types as usual
- Trackpoint drift is filtered: sparse single counts are dropped until a
  real push starts (tune `TP_DRIFT_*` in config.h) 🖱️

### Caps Lock Toggle
- Press both shift keys simultaneously to toggle Caps Lock
- The Shift icon on the OLEDs stays lit while Caps Lock is on

_I also enabled caps word when double tapping on left shift. 🙌🏼_

## 🔧 Configuration

### Hardware Setup
- **Master Side**: Right half (configured in config.h)
- **Trackpoint**: Right side, PS/2, with drift filter and auto mouse layer
- **OLED**: Both halves, with status indicators for layer, modifier keys and base layout

### Build Environment
- Uses Docker for consistent builds (especially since it wouldn't build on Apple Silicon)
- Built as `holykeebs/corne` (holykeebs copy of CRKBD rev1, RP2040)

## 📁 File Structure

```
keyboards/holykeebs/corne/keymaps/phaberest/
├── keymap.c        # Main keymap logic and combos
├── enums.h         # Layer names
├── config.h        # Hardware and feature configuration
├── rules.mk        # Build feature enables
├── oled.c          # OLED display: layer, modifiers, layout and my Oh My Bugs logo
├── glcdfont.c      # Custom font (contains mac keys icons)
└── keymap.svg, keymap_drawer.yaml, keymaps_corne.pdf  # Keymap docs
```

---

*This configuration is continuously evolved for optimal typing efficiency and comfort. The combination of layout flexibility, extensive combos, and innovative input methods makes this a truly personalized typing experience.*
