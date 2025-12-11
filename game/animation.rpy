transform fullscreen_fade:
    alpha 0.0
    pause 0.5
    linear 0.5 alpha 1.0

transform portrait_zoom:
    zoom 0.8
    alpha 0.0
    parallel:
        easein 1.0 zoom 1.0
    parallel:
        easein 0.8 alpha 1.0

transform text_popup:
    yoffset 30
    alpha 0.0
    easein 0.8 yoffset 0 alpha 1.0

transform glow_effect:
    alpha 0.3
    rotate 0
    block:
        linear 15 rotate 360
        repeat

transform button_fade:
    alpha 0.0
    pause 2.5
    easein 0.8 alpha 1.0

transform toast_appear:
# 初始状态：完全透明，在屏幕上方外
    alpha 0.0 yoffset -50
# 入场：快速滑入并淡入 (0.3秒)
    on show:
        easeout 0.3 alpha 1.0 yoffset 0
    # 等待约2.7秒后，开始离场
    on hide, replaced:
    # 离场：快速淡出并向上收缩 (0.4秒)
        easein 0.4 alpha 0.0 yoffset -50

