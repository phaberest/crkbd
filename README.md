# Phaberest's Corne Keyboard Configuration

Welcome to the brain of my holykeebs Corne (CRKBD), running on QMK. QWERTY and Colemak-DH share one roof and get along, combos cover pretty much every symbol, the OLEDs keep an eye on what I'm doing, and the F-keys are typed in binary (yes, on purpose). There's a trackpoint too, but it's on an extended nap for now.

![Keymap Layout](keyboards/holykeebs/corne/keymaps/phaberest/keymap.svg)

The full keymap, every layer included, is in the
**[keymap PDF](keyboards/holykeebs/corne/keymaps/phaberest/keymaps_corne.pdf)**.

## Who it's built for

Me, mostly. I'm a developer, so the keyboard spends its days on code: brackets,
operators and symbols live on combos and on the numbers layer, never more than
a chord away. I work mainly on macOS and sometimes on Linux, always inside a
tiling window manager that uses Alt as its mod key, which is why Alt sits right
under the left thumb. Copy and paste follow the OS on their own, so switching
machine doesn't mean relearning shortcuts.

Gaming is a side quest: a bit of Minecraft and not much else. The gaming layer
is built for that kind of relaxed play, with WASD, a short hotbar and a quick
way to type in chat, not for 300 APM.

## What's inside

**Two layouts, one set of habits.** QWERTY (layer 0) and Colemak-DH (layer 1),
switchable from the function layer and remembered across reboots (EEPROM).
Every combo sits on the same physical keys in both layouts, so the finger
moves stay the same whichever one is on.

**Fancy ways to press keys.**
- Combos for symbols, brackets and special characters (a lot of them)
- F1-F24 typed in binary on the left home row
- A gaming layer with a chat mode, so typing mid-game doesn't mean leaving it
- A mouse layer on the held ESC key
- OS-aware copy and paste (Cmd or Ctrl, depending on the detected OS) and the
  macOS screen capture keys

**OLEDs.** They show the active layer, the modifiers being held (GUI, Alt,
Ctrl, Shift) and the base layout letter: **Q** (QWERTY), **C** (Colemak-DH) or
**G** (gaming). The My Oh My Bugs logo shows up while the mouse layer is on.

## Building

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

`build.sh` compiles inside QMK's Docker image (`util/docker_build.sh`), so the
only thing you need installed is Docker. The build outputs
`holykeebs_corne_phaberest.uf2` in the repo root, ready for flashing. Set
`QMK_FIRMWARE` to use a firmware checkout somewhere else.

To update, run `git submodule update --remote --depth 1 qmk_firmware` and merge
[holykeebs/qmk-userspace](https://github.com/holykeebs/qmk-userspace) `hk-master`.

## Layers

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
- F1-F24 in binary on the left home row (see
  [Bitwise function keys](#bitwise-function-keys))
- QWERTY/Colemak-DH toggle (top right) and gaming layer toggle (bottom right)
- macOS screen capture: desktop, area and screen recording (right index column)

### Layer 5: Gaming
- Left hand: WASD shifted one column in, hotbar 1-3, F1-F4, Esc, Tab and modifiers
- Right hand: numpad, mouse clicks on the thumbs, chat and exit on the outer column,
  both hold-only so a graze does nothing
- No combos while it is on

### Layer 6: Mouse (hold ESC)
- Mouse movement and scroll wheel
- Mouse buttons on the right thumb
- Soft reset (reboot) of the keyboard

## Combos

Learn the finger moves once and they work on both layouts: your muscle memory
doesn't care which one is on. The tables list the keys for both.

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

### Emojis
| Combo | QWERTY Keys | Colemak Keys | Output |
|-------|-------------|--------------|--------|
| Hands | T+Y | B+J | 🙌🏼 |
| Laugh | G+H | G+M | 😂 |
| Heart | B+N | V+K | ❤️ |

These go through the macOS emoji picker (Cmd+Ctrl+Space), so on other systems
they'll need some tweaking.

### Utility Combos
| Combo | Keys | Action |
|-------|------|--------|
| Word Delete | 4+5 on the numbers layer | Alt+Backspace |
| Forward Delete | 5+6 on the numbers layer | Delete |

## The fun bits

macOS is home, so a few things (the emoji combos, the screen capture keys)
assume it. Linux gets everything else.

### Layout switching
The toggle is on the function layer, the choice survives a reboot, and the
combos follow the active layout on their own.

### Bitwise function keys
Need F13? That's A+F+... wait, let me do the math. Each key on the left home
row is a bit: A = 1, S = 2, D = 4, F = 8, G = 16. Hold the ones that add up to
the F-key you want: A+D = F5, S+F = F10. Five fingers, five bits, 24 F-keys.
Nerdy? Absolutely.

*Idea brutally copied from [this excellent article](https://leanrada.com/notes/developing-bitwise-input-method/), full credit to the original author!*

### Gaming mode
WASD and game keys on the left, numpad and clicks on the right. Hold the chat
key and you're back on the base layer to type; open the game's chat yourself
(`T` in Minecraft). A tap of Enter sends you back to gaming, Esc doesn't, so
press Enter after cancelling. The exit key is hold-only too, so a panicked
graze mid-fight doesn't drop you back into Colemak.

### Mouse layer
Hold ESC (left home row) for mouse movement, scroll wheel and buttons.

*My trackpoint is currently fucked up, so I temporarily disabled it: the
firmware is built without any pointing device, and the old auto mouse layer on
trackpoint movement is off.*

### Caps Lock
Press both Shift keys together to toggle Caps Lock; the Shift icon on the OLEDs
stays lit while it's on. A double tap on left Shift turns on Caps Word instead.

## Configuration

### Hardware

![My Corne on the desk](images/phaberest_corne.webp)

The real thing, with a Magic Trackpad in between to make up for the
trackpoint's nap (it's the red dot on the right half).

- **Master side**: right half (set in config.h)
- **Trackpoint**: right side, temporarily disabled (no pointing device in the build)
- **OLED**: both halves, showing layer, modifiers and base layout

### Build environment
- Builds in Docker through `build.sh`, which also gets around the native
  toolchain not building on Apple Silicon
- Built as `holykeebs/corne` (holykeebs copy of CRKBD rev1, RP2040)

## File structure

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

`keymap.svg` and `keymaps_corne.pdf` are generated from `keymap_drawer.yaml`
(edited by hand, it does not read `keymap.c`): a GitHub Action redraws and
commits them on push, `.github/scripts/draw-keymap.sh` does it locally (Docker).
`git config core.hooksPath .githooks` enables a pre-commit check that blocks
key or combo changes in `keymap.c` committed without the yaml.

---

*Forever a work in progress: every time I think it's done, my pinky files a complaint.*
