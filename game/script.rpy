default intelligence = 5
default combat = 5
default social = 5
default stealth = 5
default temp_worker_chat = ChatGroup("临时工协作群（6）")

label before_main_game:
    $ define_all_intel_items()
    default unlocked_characters = []
    return 

label start:
    show screen character_status
    show screen intel_button()
    # 1. 全屏提要显示（建议在animations.rpy中添加打字机效果transform：typewriter）
    scene black
    show text "{size=36}{cps=20}提要{/cps}{/size}" at truecenter with dissolve
    pause 1.0
    hide text with dissolve
    
    # 添加 {color=#FFFFFF} 设置文字为白色
    show text "{size=28}{color=#FFFFFF}{cps=15}华南的廖忠死了。{/cps}{/color}{/size}" at truecenter with dissolve
    pause 1.5
    hide text with dissolve
    
    show text "{size=28}{color=#FFFFFF}{cps=15}他手底下的临时工涉嫌杀死自己的上司后叛逃。{/cps}{/color}{/size}" at truecenter with dissolve
    pause 2.0
    hide text with dissolve
    
    show text "{size=28}{color=#FFFFFF}{cps=15}而总部的命令是：{/cps}{/color}{/size}" at truecenter with dissolve
    pause 1.5
    hide text with dissolve
    
    # 这两行在红色基础上再包裹白色，会优先显示最内层的红色，所以只需改最外层的颜色标签
    show text "{size=32}{color=#FFFFFF}{cps=15}{color=#FF5555}由其他六名临时工联手追捕叛逃者。{/color}{/cps}{/color}{/size}" at truecenter with dissolve
    pause 2.0
    hide text with dissolve
    
    show text "{size=32}{color=#FFFFFF}{cps=15}{color=#FF5555}活要见人，死要见尸。{/color}{/cps}{/color}{/size}" at truecenter with dissolve
    pause 2.0
    hide text with dissolve
    
    # 2. 身份介绍与人物卡解锁
    scene bg dark_room:
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with fade

    show text "{size=36}{cps=15}你的身份{/cps}{/size}" at truecenter with dissolve
    pause 1.0
    hide text with dissolve
    
    "张楚岚，临时工，所属地：华北。"
    # 解锁张楚岚人物卡
    $ add_to_unlocked("player")
    pause 1.0
    
    show text "{size=36}{cps=15}你的目的{/cps}{/size}" at truecenter with dissolve
    pause 1.0
    hide text with dissolve
    
    "表面是完成公司的指示，追捕叛逃者陈朵。\n实际上，却是要保护冯宝宝的临时工身份——这关乎你对她的承诺。"
    # 解锁冯宝宝人物卡
    $ add_to_unlocked("baobao")
    pause 1.0
    
    # 3. 背景解释（润色后）
    scene bg city_night:
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with fade

    "临时工只与各自的负责人单线联系，游离在公司常规体系之外，这次叛逃者的出现给予了公司发难的由头。"
    
    "你敏锐地预感到，这次追捕任务的结果，将直接关系到临时工制度的存亡。\n临时工为公司处理那些见不得光的事，作为交换，公司提供给他们合法的身份。\n可一旦任务失败，他们也将以假身份承担一切后果..."
    
    "必须谨慎行事。\n你决定与冯宝宝一同前往六盘水，表面上执行追捕任务，\n暗地里则要摸清各方势力的意图，保护好华北的立场。"
    pause 1.0
    
    # ==================== 第一章：情报获取 ====================
label chapter_1_intelligence:
    scene bg beijing_office:
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with fade

    "【华北 哪都通办公室】"
        
    # 获取陈朵档案
    "你从负责人徐四那里收到了叛逃者的档案。"
    $ add_to_unlocked("chenduo")
    pause 1.5
        
    # 获得情报：陈朵档案（建议作为特殊情报处理）
    "档案显示：陈朵，原'药仙会'的蛊身圣童。"
    $ intel_manager.obtain("bg_yaoxianhui")
    show screen intel_toast("药仙会背景", style="intel")
    pause 0.5
        
    # 获取徐四的情报
    "徐四将最新情报转交给你："
    show screen intel_toast("徐四的情报", style="intel")

    "『陈朵到六盘水以后，和一个叫万良才的人有接触。』"
    "『万良才，五十六岁，离异，无异人背景，经营一家小吃店，卖羊肉粉。』"
        
    $ intel_manager.obtain("intel_xusi")
        
    $ intel_manager.activate_task("task_investigate_wan")
        
    pause 1.0

    show screen chat_group_screen() 

    # 2. 底部对话框：显示旁白或内心活动
    "你打开了临时工聊天群，一条新消息弹了出来。"
    
    # 3. 聊天群界面：添加第一条群消息
    $ temp_worker_chat.add_message("xiaozizai", "华东的，叫我老肖就行。")
    pause 1.0
    $ temp_worker_chat.add_message("xiaozizai", "39岁，我有点残暴。")
    pause 1.5
    $ add_to_unlocked("xiaozizai")
    # 5. 聊天群界面：继续群聊
    $ temp_worker_chat.add_message("xiaozizai", "【发红包】")
    pause 1.0
    
    # 6. 底部对话框：提示玩家选择，并用标准menu菜单
    "一个红包出现在屏幕上。"
    
    menu:
        "你选择："
        "抢红包":
            $ temp_worker_chat.add_message("system", "你领取了红包", is_system=True)
            pause 0.8
            $ temp_worker_chat.add_message("system", "手慢了，红包抢完了", is_system=True)
            pause 1.0
            $ temp_worker_chat.add_message("xiaozizai", "(◣_◢)竟然都在")
            narrator "你点了下去，但显然有人比你更快。"
            
        "不抢，静静看着":
            $ temp_worker_chat.add_message("system", "你选择了不领取红包", is_system=True)
            pause 0.8
            $ temp_worker_chat.add_message("xiaozizai", "(◣_◢)竟然都在")
    
    "你退出了红包界面，群内暂时陷入了沉默。"
    inner_voice "这次任务，看来得步步为营了..."
    
    hide screen chat_group_screen
    
    jump chat_with_thoughts_example

label chat_with_thoughts_example:
    scene bg hotel_room: 
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with fade

    "【六盘水 临时落脚点】"
        
    "你打开手机，进入了这次任务的临时工联络群。"
    show screen chat_group_screen() 
    hide screen chat_group_screen
    menu:
        "你选择："
        "发消息":
            $ temp_worker_chat.add_message("player", "各位，你们到了吗？")
            pause 0.8
            $ temp_worker_chat.add_message("system", "20min later...", is_system=True)
            
        "沉默":
            inner_voice "这群里潜水的家伙不少...还是先别冒头。"
    show screen chat_group_screen()
    pause 2.0
    $ temp_worker_chat.add_message("xiaozizai", "完全没有人提集结的事情，是不准备露面了吗？")
    pause 2.0
    $ temp_worker_chat.add_message("xiaozizai", "这样吧，这个万良才我去接触，如果你们都不想露面，这个任务由我一个人完成也行。")
    pause 1.5
    $ temp_worker_chat.add_message("wangzhenqiu", "肖哥，我跟你去，嘿嘿..")
    pause 2.0
    $ temp_worker_chat.add_message("wangzhenqiu", "也不知道其他家伙到底有多见不得人。")
    pause 2.0
    $ temp_worker_chat.add_message("wangzhenqiu", "嘿嘿，这次任务最好刺激点。")
    pause 2.0
    $ add_to_unlocked("wangzhenqiu")
    inner_voice "乐子人？"
    pause 1.0
    $ temp_worker_chat.add_message("heiguaner", "别想得太简单！混球！")
    pause 0.5
    $ add_to_unlocked("heiguaner")
    pause 1.0
    $ temp_worker_chat.add_message("heiguaner", "陈朵的情报都是我个人的线人提供的，他已经被杀了！")
    pause 2.0
    $ temp_worker_chat.add_message("heiguaner", "创口与记录中陈朵的手段不符，陈朵可能有同伙！")
    pause 2.0
    $ intel_manager.obtain("clue_1")
    show screen intel_toast("线索：非陈朵的创口", style="clue")
    hide screen chat_group_screen
    

    $ result = skill_check(intelligence, difficulty=50)
    
    # 显示Roll点结果
    show screen roll_animation(result)
    pause 2.0
    
    if result["success_level"] in ["failure","critical_failure"]:
        "你虽然得到了这个情报，但并没有立刻意识到其中的深意。"
    else:    
        "你心中一惊，线人被杀，而且手段与陈朵不符。这不仅仅是一次简单的临时工叛逃事件，背后可能隐藏着更大的阴谋。你立刻提高了警惕。"
        $ has_alert_buff = True
        $ change_stat("intelligence", 1)  # 因为这次思考，智慧+1
   
    pause 1.0
        
        # ==================== 第二章：初次接触 ====================
label chapter_2_first_contact:
    scene bg liupanshui_street:
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with fade

    "【六盘水市区】"
            
    "按照地址，你和冯宝宝来到了万良才的羊肉粉店附近，发现已经有人在现场。"
    "其中一人身形高大，气质沉稳，应该就是华东的'老肖'。"
    "另一人则挂着玩世不恭的笑容，正是西南的'球儿'——王震球。"
    "你示意宝宝，决定先隐藏起来观察情况..."
    menu:
        "隐藏起来":
            $ result = skill_check(stealth, difficulty=60)
            show screen roll_animation(result) # 显示Roll点结果
            pause 2.0

            if result["success_level"] == "critical_success":
                jump investigate_wan_hide_critical_success
            elif result["success_level"] == "critical_failure":
                jump investigate_wan_hide_critical_failure
            elif result["success"]:
                jump investigate_wan_hide_success
            else:
                jump investigate_wan_hide_failure
            
label investigate_wan_hide_critical_success:
    "你如同影子般完美融入环境，连呼吸都与周围的空气融为一体。\n肖自在和王震球出现在现场，他们完全没有察觉到你就在三米之外。"
    
    $ change_stat("stealth", 2)  # 大成功加2点隐匿
    
    "你听到了他们的完整对话，获得了宝贵的情报。"
    jump continue_investigation_hidden

# 成功分支
label investigate_wan_hide_success:
    "你成功隐藏了自己的气息，蹲在角落的阴影中。\n肖自在和王震球出现在现场，他们环顾四周，没有发现你的存在。"
    
    $ change_stat("stealth", 1)
    
    "你听到了部分对话，了解了基本情况。"
    jump continue_investigation_hidden

# 失败分支
label investigate_wan_hide_failure:
    "你的隐匿不够完美，衣角露出了阴影之外。\n肖自在立刻察觉到了异样，目光锐利地投向你的方向。"
    
    $ change_stat("stealth", -1)  # 失败减1点隐匿
    $ change_stat("social", 1)    # 但增加了社交（因为要解释）
    
    "你们被发现了，不得不现身。"
    jump meeting_other_temp_workers

# 大失败分支
label investigate_wan_hide_critical_failure:
    "你踩到了一根枯枝，发出清脆的'咔嚓'声。\n更糟糕的是，冯宝宝没理解你的手势，直接从藏身处走了出来。"
    
    $ change_stat("stealth", -2)  # 大失败减2点隐匿
    
    "肖自在和王震球一脸错愕地看着你们，场面极度尴尬。"
    jump meeting_other_temp_workers
            
label meeting_other_temp_workers:
    "王震球斜过眼，挑眉笑道："
    show wangzhenqiu_scene:
        zoom 0.35
        xalign 0.0
        yalign 1.0
    with dissolve
    q "这违规了吧？华北的竟然是两个人！"
    q "而且呀，'不摇碧莲'竟然也是临时工？"
    hide wangzhenqiu_scene with dissolve
    "你面不改色地回应："
    p "我不是临时工，这位才是。你们叫她'宝儿'就行，这是华北历届临时工的代号。"
    jump continue_investigation_hidden
            
label continue_investigation_hidden:
    show xiaozizai_scene:
        zoom 0.85
        xalign 0.0
        yalign 1.0
    with dissolve
    s "我打听过了。陈朵来这里，是向万良才打听一名叫做'梅金凤'的婆婆。"
    s "那位婆婆对这家的羊肉粉爱不释手，但因为不常出门，花大价钱让万良才把粉送到她的隐居处。"
    s "陈朵问他要了那位婆婆的地址和地图就走了。"
    s "我把这个地址要了过来。"
    hide xiaozizai_scene with dissolve
            
    $ intel_manager.obtain("intel_laoxiao")
    show screen intel_toast("老肖的情报", style="intel")
            
    # 二壮首次介入
    "突然，老肖的手机震动了一下。"
    $ start_chat_session(
    ("system", "临时工任务群（6）", 0.5),
    ("gaoerzhuang", "老肖你手里拿的是什么东西？", 1.0),
    )
    $ add_to_unlocked("gaoerzhuang")  # 高二壮首次被提及
            
    inner_voice "原来还有人在暗中盯着这一切..."
            
    $ intel_manager.obtain("intel_erzhuang_1")
    show screen intel_toast("二壮的情报", style="character")
    
    $ add_chat_message("xiaozizai","陈朵特意把这封信留给万老板，说'有人来打听我，就把这封信交给他'。")
            
    $ intel_manager.obtain("intel_cottage_location")
    show screen intel_toast("小屋的位置", style="intel")
            
    $ intel_manager.activate_task("task_jinfeng_cottage")
    # 二壮警告
    $ add_chat_message("gaoerzhuang","不要打开那封信。")
    pause 1.0
    hide screen chat_group_screen
            
    # ==================== 遭遇袭击 ====================
    scene bg alley_night:
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with hpunch

    "突然，异变陡生！"
    "四周涌出成群的黑色老鼠，眼睛泛着红光，疯狂地向你们扑来！"
            
    $ result = skill_check(combat, difficulty=55)
    
    show screen roll_animation(result)
    pause 2.0
    
    if result["success_level"] == "critical_success":
        jump rat_attack_critical_success
    elif result["success_level"] == "critical_failure":
        jump rat_attack_critical_failure
    elif result["success"]:
        jump rat_attack_success
    else:
        jump rat_attack_failure
label rat_attack_critical_success:

    "你眼神一凛，周身炁劲爆发！\n瞬间，所有老鼠都被震飞出去，倒地不起。"
    $ change_stat("combat", 2)
    "肖自在微微点头："
    s "不错的身手。"
    jump after_rat_attack

label rat_attack_failure:
    "鼠群太过凶猛，你被几只老鼠咬伤了小腿。"
    $ change_stat("combat", -1)  # 失败减点数
    "肖自在一挥手，炁劲将鼠群全部震开。"
    s "小心点。"
    jump after_rat_attack

    label rat_attack_success:
    "你迅速出手，精准地击飞了几只领头的老鼠。\n鼠群暂时停止了攻击。"
    $ change_stat("combat", 1)
    s "反应挺快。"
    jump after_rat_attack

label rat_attack_critical_failure:
    "你完全低估了鼠群的攻击性！\n成百上千的老鼠瞬间将你淹没，多处被咬伤。"
    $ change_stat("combat", -2)
    "肖自在迅速出手，强大的炁劲将鼠群全部消灭"
    s "太大意了。"
    jump after_rat_attack


label after_rat_attack:
    $ intel_manager.obtain("char_laoxiao_means")
    $ characters["xiaozizai"].unlock_detail("战斗手段", "面对突袭的鼠蛊，肖自在仅凭一记手印便将其尽数清空，展现出对炁的精妙掌控与压倒性的实力。")
    show screen intel_toast("老肖的手段", style="character")
    "危机暂时解除。"
    show screen chat_group_screen
    $ add_chat_message("gaoerzhuang","用蛊的人的东西，不要碰。")
    $ intel_manager.obtain("intel_xusi2")
    show screen intel_toast("徐四的情报2", style="intel")
    $ add_chat_message("player", "各位，我这边查到一些信息。")
    pause 1.0
    $ add_chat_message("player", "梅金凤...是全性的人。")
    pause 1.0
    $ add_chat_message("player", "而且是四十年前就加入全性的...元老级人物。")
    hide screen chat_group_screen
   
    $ intel_manager.complete_task("task_investigate_wan", 
        rewards=["获得了陈朵的情报", "解锁了老肖的人物档案"],
        stat_gains={"intelligence": 1, "social": 1}
        )
    pause
    # ==================== 第三章：山村与埋伏 ====================
label chapter_3_village_ambush:
    scene bg mountain_village:
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with fade

    "【山村外】"
        
    "根据地址，你们来到了梅金凤婆婆隐居的小屋所在的村子外。"
    show screen chat_group_screen() 
    $ add_chat_message("xiaozizai", "各位，愿意的就跟上来吧。")
    # 警觉判定
    if has_alert_buff:
        "冯宝宝突然拉住了你的衣角"
        b "...有埋伏。"
        $ add_chat_message("player","各位，有埋伏！")
        hide screen chat_group_screen
        
        s "可以呀，华北的。"
        # 获得线索2
        $ intel_manager.obtain("clue_2")
        show screen intel_toast("线索：护体法器", style="clue")
        "战斗中你注意到，袭击者身手平平，但每人身上都佩戴着能够防御恶意攻击的护体法器。"
            
        # 获得球的手段
        "王震球在战斗中展现出灵活的身手，手段花样百出。"
        $ intel_manager.obtain("char_qiu_means")
        $ characters["wangzhenqiu"].unlock_detail("战斗风格", "在遭遇战中，王震球展现出灵活多变的战斗风格，身法诡谲，善于利用环境，攻击方式充满创意与玩性。")
        show screen intel_toast("球的手段", style="character")
    else:
        "你们刚踏入村子，埋伏瞬间触发！"
        "一场混战在村口爆发。"
        "王震球在战斗中展现出灵活的身手，手段花样百出。"
        $ intel_manager.obtain("char_qiu_means")
        $ characters["wangzhenqiu"].unlock_detail("战斗风格", "在遭遇战中，王震球展现出灵活多变的战斗风格，身法诡谲，善于利用环境，攻击方式充满创意与玩性。")
        show screen intel_toast("球的手段", style="character")
        
    # ==================== 老孟登场 ====================
    "就在战斗胶着之际，一个声音从远处传来："
    "『停手吧！』"
        
    "一个戴着眼镜、气质温和的中年男人缓步走来。"
    show laomeng_scene:  # 老孟立绘
        xalign 0.0
        yalign 1.0
    with dissolve
    m "西北的，叫我老孟就行。"
    m "大家都在吧？我求求各位...能不能放陈朵一条生路？"
    hide laomeng_scene with dissolve
        
    $ add_to_unlocked("laomeng")  # 老孟首次登场
        
    "众人停手，看向这位不速之客。"
        
    "老孟深吸一口气，说出了震惊所有人的话："
    m "把她从'药仙会'带出来的...就是我。"
        
    # 获得老孟的请求
    $ intel_manager.obtain("intel_laomeng_request")
    show screen intel_toast("老孟的请求", style="intel")
        
    # 药仙会详情
    "在老孟的讲述中，一个骇人听闻的真相逐渐展开："
    "『药仙会』，一个追求极致蛊术的邪恶组织。"
    "他们收集四十九个婴儿，用已知的所有蛊毒以微妙的计量喂养这些孩子..."
    "最后活下来的，就是'蛊身圣童'。"
        
    m "由于我的能力，被借调参与了那次围剿药仙会的行动。"
    m "也就是在那次行动中...我解救出了陈朵。"
    m "按道理她是无罪的，但她身上的蛊毒太过危险..."
    m "最重要的是，从出生开始，她没有受过人类应有的教育..."
    m "诶，这么说对不起老廖，但看到她成为临时工，我是为她开心的，至少活得像个人了，是不是？"
    m "直说吧，我这次来的目的，就是不让你们杀死陈朵！"
    m "那孩子太可怜了，你们给她留一次机会吧！"
    $ start_chat_session(
        ("system", "临时工任务群（6）", 0.5),
        ("gaoerzhuang", "挺老孟。陈朵，抓活的。", 1.0),
        ("heiguaner", "我听大家的。", 1.5),
    )
    hide screen chat_group_screen
    
    pause 1.0
    
    # ==================== 第四章：金凤婆婆的小屋 ====================
label chapter_4_golden_phoenix_cottage:
    scene bg forest_cottage:
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with fade

    "【梅金凤隐居处】"
        
    p "这就是陈朵的目的地。"
        
    "然而小屋前一片狼藉，显然发生过激烈的争斗。"
    "一个老头瘫坐在地上，神情颓败。"
        
    show xiaozizai_scene:
        zoom 0.85
        xalign 0.0
        yalign 1.0
    with dissolve

    s "全性，夏柳青。"
    hide xiaozizai_scene with dissolve
        
    show xialiuqing_injured :
        zoom 0.7
        xalign 0.0
        yalign 1.0
    with dissolve

    x "你们是什么人？跟那个邪门的小家伙一伙的？"
    hide xialiuqing_injured with dissolve
        
    "王震球却眼睛一亮："
    show wangzhenqiu_scene:
        zoom 0.35
        xalign 0.0
        yalign 1.0
    with dissolve

    q "我去，今天什么日子，真巧！"
    q "肖哥，夏老头的手段超有趣，当年我为了和他学手段，差点就答应了加入全性呐！"
    hide wangzhenqiu_scene with dissolve
        
    # 获得球儿的过去
    $ intel_manager.obtain("char_qiu_past")
    $ characters["wangzhenqiu"].unlock_detail("过往经历", "曾主动接近全性元老夏柳青，试图学习其手段，甚至一度考虑加入全性，展现出对异人手段近乎痴迷的追求。")
    show screen intel_toast("球儿的过去", style="character")
        
    # 讨论如何处理夏柳青
    s "怎么看，各位。"
    $ start_chat_session(
    ("system", "临时工任务群（6）", 0.5),
    ("heiguaner", "问问清楚，如果不是任务的对立面，没必要节外生枝。", 1.0),
    ("player", "同意。", 1.5),
    )
    hide screen chat_group_screen
    
    q "老爷子，到底发生了什么？"
        
    # 夏柳青的情报
    show xialiuqing_injured:
        zoom 0.7
        xalign 0.0
        yalign 1.0
    with dissolve

    x "我来找金凤...来了个小姑娘，什么都没说就要带金凤走。"
    x "她一身蛊毒，还蛮扎手...老夫也还能应付。"
    x "没想到这小姑娘还带来不少帮手！"
    x "这些人水平不怎么样，可邪门的是——人人都佩戴着法器！"
    x "结果我不小心着了他们的道，金凤...更是被他们用诡异的手段掳走了！"
    hide xialiuqing_injured with dissolve
        
    $ intel_manager.obtain("intel_xialiujing")
    show screen intel_toast("夏柳青的情报", style="intel")
        
    # 获得线索3
    $ intel_manager.obtain("clue_3")
    show screen intel_toast("线索：人人佩戴法器", style="clue")
        
    # 夏柳青的请求
    "夏柳青看向王震球，语气罕见地带上了一丝恳求："
    show xialiuqing_injured:
        zoom 0.7
        xalign 0.0
        yalign 1.0
    with dissolve

    x "球儿...我这辈子没有正经传人，你算半个。"
    x "你还忽悠了我...你要还有良心..."
    x "求求你，去把金凤救回来！"
    hide xialiuqing_injured with dissolve
        
    $ intel_manager.obtain("intel_xialiujing_request")
    show screen intel_toast("夏柳青的请求", style="intel")
    $ intel_manager.complete_task("task_jinfeng_cottage", 
    rewards=["你改变了想法"],
    stat_gains={"intelligence": 1, "social": 1}
    )
    pause

    $ intel_manager.activate_task("task_chase_chenduo")
    pause 1.0
    
    # ==================== 第五章：工厂追击 ====================
label chapter_5_factory_chase:
    scene bg abandoned_factory:
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with fade

    "【城郊废弃工厂】"
        
    "根据二壮提供的实时情报，你们追踪到了陈朵一行的落脚点。"
    $ intel_manager.obtain("intel_erzhuang_2")
    show screen intel_toast("二壮的情报", style="intel")
    # 二壮的情报2
    $ start_chat_session(
    ("system", "临时工任务群（6）", 0.5),
    ("gaoerzhuang", "各位，事情大条了。", 1.0),
    ("gaoerzhuang","他们在城郊的工厂休息，除了陈朵，还确认了一个人的身份...", 1.0),
    ("gaoerzhuang", "黄涛。在公司的档案中，直到今天，判定都是普通人。", 1.5),
    )
    hide screen chat_group_screen
   
    # 获得线索4
    $ intel_manager.obtain("clue_4")
    show screen intel_toast("线索：黄涛是普通人", style="clue")
        
    m "不可能吧？就算是法器，也要运炁来驱使啊！普通人？！"
        
    # 工厂战斗（简略）
    "战斗在工厂内爆发。这一次，袭击者使用的是诡异的蚊子蛊。"
        
    # 老孟的手段
    "老孟出手了，他的手段温和却有效，巧妙地控制住了蚊蛊的扩散。"
    $ intel_manager.obtain("char_laomeng_means")
    $ characters["laomeng"].unlock_detail("能力特点", "应对蚊蛊时，老孟展现出与动物沟通、安抚的能力，手法温和精准，以最小伤害控制局面，体现其一贯的慈悲心性。")
    show screen intel_toast("老孟的手段", style="character")
        
    s "遭！陈朵要逃了！"
        
    menu:
        "陈朵试图趁乱逃走，你决定："
        "加入战斗，拦截陈朵":
            "你和冯宝宝试图拦截陈朵，但被其他敌人缠住。"
        "指挥全局，封锁出口":
            "你试图指挥其他人封锁工厂出口，但场面混乱。"
        
    "你们追出工厂，激战之中，一辆汽车猛地冲入战场！"
    "车上跳下一个男人，他身上的法器发出强光，挡住了所有人的攻击。"
    "趁此间隙，他拉上陈朵，驾车疾驰而去..."
        
    $ intel_manager.complete_task("task_chase_chenduo", 
    rewards=["你进行了战斗", "你发现了陈朵的意图"],
    stat_gains={"combat": 1, "intelligence": 1}
        )
    pause
    
    # ==================== 第六章：临时工会议 ====================
    label chapter_6_temp_workers_meeting:
    scene black with dissolve
    "六盘水，某处废弃工厂"
    
    show bg factory_interior:
        size (1920, 1080)     # 指定目标尺寸
        fit "cover"           # 使用“覆盖”模式填满屏幕，这是背景图的最佳选择
        xalign 0.5            # 水平居中
        yalign 0.5            # 垂直居中
    with fade
    "你们六名临时工分散站在这个废弃工厂的不同位置。"
    "气氛微妙而紧张。"
    
    "每个人都在暗中观察其他人，评估着局势。"
    
    "肖自在面无表情地站在一处废弃机器旁。"
    "王震球靠在墙上，脸上带着玩味的笑容。"
    "老孟不安地搓着手，眼神躲闪。"
    "还有华中、东北的临时工也在场，但暂时没有表露身份。"
    
    
    inner_voice "到了六盘水，发现了这么多异常情况..."

    #python:
        #clues_obtained = 0
        #for item_id in ["clue_1", "clue_2", "clue_3", "clue_4"]:
            #if intel_manager.has_item(item_id):
                #clues_obtained += 1
    python:
        clues_obtained = 0
        print("=== 开始线索判定 ===") # 调试行
        for item_id in ["clue_1", "clue_2", "clue_3", "clue_4"]:
            has_it = intel_manager.has_item(item_id)
            print(f"线索 {item_id}: {has_it}") # 调试行
            if has_it:
                clues_obtained += 1
        print(f"总计获得线索数: {clues_obtained}") # 调试行   


    # 根据线索数量揭示不同层级的推论
    if clues_obtained >= 1:
        "结合线索，你推断：炼器师稀少与那伙人人人都有法器矛盾..."
        "这伙人背后，可能有数量不明的炼器师在撑腰。"
        
    if clues_obtained >= 2:
        "陈朵背后有一个初具规模的组织，任务简报中却只字未提..."
        "若任务失败，董事会就能将临时工的管辖权从负责人手中收回..."
        "董事会...想当渔翁？"

    if clues_obtained >= 3:
        "敌人人均水平低，与法器质量高矛盾..."
        "这次事件，恐怕还牵扯到普通人..."

    if clues_obtained >= 2:
            "你觉得有必要试探一下其他人的态度。"
            jump probe_conversation
    else:
            jump keep_silent

# ==================================================================
# 选择试探后的剧情
# ==================================================================
label probe_conversation:
    
    "你清了清嗓子，打破了沉默。"
    p "各位，这一路上，大家应该都发现了不少异常吧？"
    p "万良才被杀，现场有第三方痕迹，敌人的法器..."
    s "嗯。"
    q "嘿嘿，是有点不对劲呢~"
    m "是、是啊...总觉得哪里别扭。"
    "王震球突然发言："
    q "老孟，你怎么看上面的指示？"
    "老孟愣了一下："
    m "上面怎么说，我服从就是了。'"
    
    m "老孟的回答让你心中一动。"
    inner_voice "这种模棱两可的回答...他在隐藏什么？"
    
    # ==============================================================
    # 第一次Roll点：智慧检定
    # ==============================================================
    "你需要分析老孟这句话背后的含义..."
    
    $ result = skill_check(intelligence, difficulty=60)
    
    show screen roll_animation(result)
    pause 2.0
    
    if result["success_level"] == "critical_success":
        jump wisdom_check_critical_success
    elif result["success_level"] == "critical_failure":
        jump wisdom_check_critical_failure
    elif result["success"]:
        jump wisdom_check_success
    else:
        jump wisdom_check_failure

# ==================================================================
# 智慧检定分支
# ==================================================================

# 大成功分支
label wisdom_check_critical_success:
    "你的思维飞速运转，瞬间想通了所有关键点："
    "1. 老孟这句话看似顺从，实则在提醒大家注意'上面'的态度"
    "2. 其他临时工的反应都很微妙，没人真正表态"
    "3. 这意味着...所有人都察觉到了异常，但谁也不愿先挑明"
    "4. 董事会和负责人之间的关系出现了裂痕"
    
    inner_voice "原来大家都知道...大家都心知肚明。"
    inner_voice "这次任务根本就是个局！"
    
    $ change_stat("intelligence", 3)  # 大成功加3点智慧
    
    "你现在对整个局势有了清晰的把握。"
    
    jump after_wisdom_check

# 成功分支
label wisdom_check_success:
    "你仔细分析老孟的话。"
    inner_voice "这种含糊的回应...不像是老孟平时直来直去的风格。"
    inner_voice "他是在暗示什么吗？"
    
    inner_voice "老孟知道些什么，但不敢直接说..."
    inner_voice "其他人也都没表态，这不对劲。"
    
    $ change_stat("intelligence", 1)
    
    "你意识到了问题的严重性。"
    
    jump after_wisdom_check

# 失败分支
label wisdom_check_failure:
    "你思考了一会儿，但没看出老孟的话有什么特别。"
    inner_voice "也许他就是单纯地服从命令？"
    
    inner_voice "你没有察觉到其中的深意。"
    
    jump after_wisdom_check

# 大失败分支
label wisdom_check_critical_failure:
    "你完全误解了老孟的意思。"
    inner_voice "老孟还是这么胆小怕事，一点主见都没有。"
    
    $ change_stat("intelligence", -1)
    
    "你错过了重要的警示信号。"
    
    jump after_wisdom_check

# ==================================================================
# 智慧检定后的剧情
# ==================================================================
label after_wisdom_check:
    
    "肖自在突然转向老孟："
    s "老孟，你刚才的话...什么意思？"
    "老孟紧张地摆摆手："
    m "没、没什么特别的意思。"
    q "老孟啊老孟，你还是这么不会说谎。"
    q "肖哥的意思是，你这'服从就是了'，到底是在服从谁？"
    q "是服从公司的命令，还是服从你内心的想法？"
    
    "现场气氛瞬间凝固。"
    
    "你看着这场面，知道必须说点什么。"
    "但怎么说？怎么说才能既试探出真相，又不暴露自己的底牌？"
    
    # ==============================================================
    # 第二次Roll点：社交检定（必须失败）
    # ==============================================================
    "你需要用社交技巧来引导对话..."
    
    $ result = skill_check(social, difficulty=80)  # 难度设得很高，极难成功
    
    show screen roll_animation(result)
    pause 2.0
    
    # 由于社交必须失败，我们跳过成功分支
    if result["success"]:
        # 即使成功，我们也强制导向失败，但给出不同描述
        jump social_check_success_but_fail
    else:
        # 根据失败程度跳转
        if result["success_level"] == "critical_failure":
            jump social_check_critical_failure
        else:
            jump social_check_failure

# ==================================================================
# 社交检定分支（全部导向失败）
# ==================================================================

# 理论上的"成功"分支（但剧情需要失败）
label social_check_success_but_fail:
    "你深吸一口气，准备用更巧妙的方式来引导话题。"
    p "各位，我们是不是忽略了什么？"
    p "比如说...为什么董事会这么着急让我们处理陈朵？"
    
    q "有意思的问题。"
    q "不过张楚岚，你好像比我们更紧张啊。"
    q "华北来了两个人...你们到底在怕什么？"
    
    "你的试探被看穿了。"
    "不仅如此，还引火烧身，把注意力引到了自己身上。"
    
    $ change_stat("social", -1)  # 即使roll点成功，剧情失败也减社交
    jump after_social_check

# 失败分支
label social_check_failure:
    "你试图开口，但突然不知道该说什么。"
    inner_voice "这些临时工都是人精，一个比一个难对付。"
    "你发现自己完全被看穿了。"
    
    q "怎么不说话了，张楚岚？"
    q "你平时不是挺能说的吗？"
    
    "你张了张嘴，最终选择了沉默。"
    
    $ change_stat("social", -1)
    
    jump after_social_check

# 大失败分支
label social_check_critical_failure:
    q "那个...我们是不是该讨论一下下一步行动？"
    
    "这句话说得极其不合时宜。"
    "所有人都用奇怪的眼神看着你。"
    
    "王震球大笑起来："
    q "哈哈哈！张楚岚，你这是在转移话题吗？"
    q  "太明显了吧！"
    
    s "看来华北的两位，确实有问题。"
    
    "你的社交技巧完全失灵，反而暴露了自己的不安。"
    
    $ change_stat("social", -2)
    
    jump after_social_check
# 选择保持沉默的剧情
# ==================================================================
label keep_silent:
    
    "你决定保持沉默，继续观察。"
    
    "时间一分一秒过去，没有人说话。"
    
    "最终还是王震球打破了沉默。"
    q "诶呀，总觉得哪里别扭。"
    
    m "上面怎么说，我服从就是了。"
    
    "你继续沉默，但内心在快速思考。"
    
    # 简化版的智慧检定（不显示Roll点）
    "你分析着当前的局势..."
    $ result = skill_check(intelligence, difficulty=65)  # 难度更高，因为没参与对话

    if result["success"]:
        inner_voice "所有人都在试探...这水太深了。"
        $ change_stat("intelligence", 1)
    else:
        inner_voice "这些人到底在打什么哑谜？"
    
    q "诶？老孟，老肖，你们什么意思？"
    s "没什么意思。"
    q "嘿嘿，他们的意思就是咱被人耍了。"
    "所有人都看向王震球。"
    q "张楚岚，你怎么一直不说话？"
    q "这不像你的风格啊。"
    "你被点名了。"
    
    menu:
        "上面？抬头":
            jump look_up
        "装糊涂":
            jump play_dumb
        "继续沉默":
            jump continue_silent

label look_up:
    p "上面？抬头"
    "所有人都下意识地抬头看天花板。"
    q "什么上面？你说董事会？"
    "你意识到自己说错话了。"
    s "看来你果然知道些什么。"
    "你的社交尝试完全失败。"
    $ change_stat("social", -1)
    
    jump after_social_check

label play_dumb:
    p "什么？我不明白你在说什么。"
    q "装，继续装。"
    q "华北来两个人就已经够奇怪了，你还在这装糊涂。"
    "你的装糊涂策略被识破了。"
    $ change_stat("social", -1)
    
    jump after_social_check

label continue_silent:
    "你选择继续沉默。"
    q "好吧，既然你不想说。"
    q "不过张楚岚，记住一句话：临时工之间，有时候需要一点默契。"
    jump after_social_check

label after_social_check:
    
    "王震球收敛笑容，表情变得严肃。"
    q "肖哥，你觉得华北这两什么路数？'"
    "肖自在平静地说:"
    s "刀。"
    "他指了指冯宝宝。"
    "然后指向你："
    s "操刀鬼。"
    q "方便某些任务一旦失手公司甩锅，临时工在任务中基本不会和负责人以外的公司人员来往..."
    q "你们居然来了两个人。不是你有问题就是她有问题。"
    "你的心跳加速。"
    inner_voice "他们看穿了冯宝宝的身份问题。"
    
    q "嘿嘿...你们到底有什么难言之隐呢？"
    "王震球停顿了一下，然后耸耸肩："
    q "呵，这些关我屁事。"
    "你愣住了。"
    q "我告诉你吧，我很满意现在的负责人...会成为临时工的我想没什么正常人...大家多少都有自己的问题。"
    q "所以你们华北的麻烦我并不关心。"
    s "上个月我过生日，老窦特意挑选了一个任务给我庆生。"
    s "我现在的日子很幸福，也不想有什么变。"
    s "各位，拜托了。"
    "短暂的沉默。"
    m "我...我也一样。"
    g "我听大家的。"
    
    # 获得初步信任
    $ intel_manager.obtain("char_team_trust")
    
    "一种微妙的共识达成了。"
    "大家各有各的秘密，各有各的难处。"
    "但在这个时刻，他们都选择了默契的互相掩护。"
    
    inner_voice "奶奶的，怪我。"
    inner_voice "看来有必要检讨一下自己和这些怪胎打交道的方式了。"
    
    "会议结束后，大家各自散去。"
    
    scene black with fade
    "你独自走在回酒店的路上，思绪万千。"
    pause 3.0
    return



