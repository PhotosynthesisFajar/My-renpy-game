init python:
    import random
    
    # 基础Roll点函数
    def skill_check(skill_value, difficulty=50, buff_modifier=0):
        """
        技能检定函数
        
        Args:
            skill_value: 技能值（智慧/战斗/社交/隐匿）
            difficulty: 难度等级，默认50
            buff_modifier: Buff带来的加值/减值
        
        Returns:
            dict: 包含检定结果的字典
        """
        dice_roll = random.randint(1, 100)
        total = dice_roll + skill_value + buff_modifier
        
        # 判定成功等级
        if dice_roll <= 5:  # 大成功
            success_level = "critical_success"
        elif dice_roll >= 95:  # 大失败
            success_level = "critical_failure"
        elif total >= difficulty + 20:  # 困难成功
            success_level = "hard_success"
        elif total >= difficulty:  # 普通成功
            success_level = "success"
        else:  # 失败
            success_level = "failure"
        
        # 记录结果
        store.last_roll_result = {
            "dice": dice_roll,
            "skill": skill_value,
            "buff": buff_modifier,
            "total": total,
            "difficulty": difficulty,
            "success_level": success_level,
            "success": total >= difficulty
        }
        
        return store.last_roll_result
    
    # 专门的战斗Roll点
    def combat_check(player_combat, enemy_combat=50):
        """
        战斗专用检定
        
        Returns:
            tuple: (结果, 差值)
        """
        player_roll = skill_check(player_combat, enemy_combat)
        
        if player_roll["success"]:
            # 计算优势程度
            advantage = player_roll["total"] - enemy_combat
            if player_roll["success_level"] == "critical_success":
                return "critical_win", advantage + 20
            else:
                return "win", advantage
        else:
            disadvantage = enemy_combat - player_roll["total"]
            if player_roll["success_level"] == "critical_failure":
                return "critical_loss", disadvantage + 20
            else:
                return "loss", disadvantage
    
    # 显示Roll点结果的函数
    def show_roll_result(result):
        """显示Roll点结果给玩家"""
        if result["success_level"] == "critical_success":
            renpy.say(None, f"大成功！骰子：{result['dice']} + 技能{result['skill']} = {result['total']}")
        elif result["success_level"] == "critical_failure":
            renpy.say(None, f"大失败！骰子：{result['dice']} + 技能{result['skill']} = {result['total']}")
        elif result["success"]:
            renpy.say(None, f"成功！骰子：{result['dice']} + 技能{result['skill']} = {result['total']}")
        else:
            renpy.say(None, f"失败！骰子：{result['dice']} + 技能{result['skill']} = {result['total']}")


    def change_stat(stat, amount):
        if hasattr(store, stat):
            current = getattr(store, stat)
            setattr(store, stat, current + amount)
            return True
        return False
    
# 存储上一次Roll点结果
default last_roll_result = None
default has_alert_buff = False


init python:
    class IntelItem:
        """所有情报/线索/人物卡的基类"""
        def __init__(self, id, name, description, category, obtained=False, related_ids=[],task_status="none"):
            """
            task_status: 任务状态
            - "none": 非任务
            - "active": 激活的任务（当前任务）
            - "completed": 已完成的任务
            """
            self.id = id # 唯一标识，如 "clue_1"
            self.name = name # 显示名称，如 "护体法器"
            self.description = description # 详细描述文本
            self.category = category # 类型: "intel"(情报), "clue"(线索), "character"(人物)
            self.obtained = obtained # 是否已获得
            self.related_ids = related_ids # 关联的其他情报ID，用于逻辑判定
            self.task_status = task_status

    # 创建游戏内唯一的情报管理器
    class IntelManager:
        def __init__(self):
            self.all_items = {} # 存储所有定义好的情报项 {id: IntelItem对象}
            self.obtained_items = [] # 按获得顺序存放已获得的情报ID
            self.active_tasks = []   # 初始化“进行中任务”列表
            self.completed_tasks = []

        def define_item(self, item):
            """定义一个新情报项（在游戏初始化时调用）"""
            self.all_items[item.id] = item

        def obtain(self, item_id):
            """获得一个情报，触发效果并归档"""
            if item_id in self.all_items and not self.all_items[item_id].obtained:
                item = self.all_items[item_id]
                item.obtained = True
                if item_id not in self.obtained_items:
                    self.obtained_items.append(item_id)
                return True
            return False

        

        def has_item(self, item_id):
            """检查是否拥有某个情报"""
            return item_id in self.all_items and self.all_items[item_id].obtained


        def get_active_tasks(self):
            # 从ID列表中取出对应的任务对象，并确保任务状态为活跃
            return [self.all_items[task_id] for task_id in self.active_tasks 
            if task_id in self.all_items and self.all_items[task_id].task_status == "active"]

        def get_completed_tasks(self):
            # 从ID列表中取出对应的任务对象
            return [self.all_items[task_id] for task_id in self.completed_tasks 
            if task_id in self.all_items]

        def complete_task(self, task_id):
            """完成任务：将其从活跃列表移至完成列表，并更新状态"""
            if task_id in self.active_tasks:
                # 1. 从活跃列表中移除
                self.active_tasks.remove(task_id)
                # 2. 添加到完成列表
                if task_id not in self.completed_tasks:
                    self.completed_tasks.append(task_id)
                # 3. 更新任务对象状态
                if task_id in self.all_items:
                    self.all_items[task_id].task_status = "completed"
                return True
            return False           

        def get_items_by_category(self, category):
            """获取某一类已获得的情报列表"""
            result = [self.all_items[iid] for iid in self.obtained_items if self.all_items[iid].category == category]
            print(f"【DEBUG】按分类'{category}'查询。已获得总数: {len(self.obtained_items)}，筛选结果: {len(result)}项") # 调试行
            for item in result:
                print(f"  - {item.id}: {item.name}")
            return result


        def activate_task(self, task_id):
            """激活一个任务"""
            if task_id in self.all_items and self.all_items[task_id].category == "task":
                item = self.all_items[task_id]
                item.obtained = True
                item.task_status = "active"
                
                if task_id not in self.obtained_items:
                    self.obtained_items.append(task_id)
                if task_id not in self.active_tasks:
                    self.active_tasks.append(task_id)
                
                # 显示任务激活弹窗
                renpy.show_screen("show_task_popup", item=item, action="激活")
                return True
            return False
        
        def complete_task(self, task_id, rewards=None, stat_gains=None):
            """完成任务并应用属性增益"""
            if task_id in self.all_items and self.all_items[task_id].category == "task":
                item = self.all_items[task_id]
                item.task_status = "completed"
                
                if task_id in self.active_tasks:
                    self.active_tasks.remove(task_id)
                
                # 应用属性增益
                store.recent_gains = []  # 重置显示列表
                if stat_gains:
                    for stat, value in stat_gains.items():
                        if hasattr(store, stat):
                            # 更新实际属性
                            current_value = getattr(store, stat)
                            setattr(store, stat, current_value + value)
                            # 添加显示文本
                            if stat == "intelligence":
                                store.recent_gains.append(f"智慧 +{value}")
                            elif stat == "combat":
                                store.recent_gains.append(f"战斗 +{value}")
                            elif stat == "social":
                                store.recent_gains.append(f"社交 +{value}")
                            elif stat == "stealth":
                                store.recent_gains.append(f"隐匿 +{value}")
                
                # 显示结算界面
                renpy.show_screen("task_settlement", task=item, rewards=rewards)
                return True
            return False
        
        def get_active_tasks(self):
            """获取所有激活的任务"""
            return [self.all_items[task_id] for task_id in self.active_tasks 
                    if task_id in self.all_items]
        
        def get_completed_tasks(self):
            """获取所有已完成的任务"""
            return [item for item in self.all_items.values() 
                    if item.category == "task" and item.task_status == "completed"]

# 实例化全局管理器
default intel_manager = IntelManager()

#定义所有情报 (IntelItem)
init python:
    def define_all_intel_items():
        # 情报类 (category="intel")
        intel_manager.define_item(IntelItem(
            id="intel_xusi",
            name="徐四的情报",
            description="陈朵到六盘水以后和一个叫万良才有接触。\n万良才，五十六岁，离异，无异人背景，经营一家小吃店（羊肉粉）。",
            category="intel"
        ))
        intel_manager.define_item(IntelItem(
            id="intel_laoxiao",
            name="老肖的情报",
            description="我打听过了，陈朵来这里向万良才打听一名叫做梅金凤的婆婆。那位婆婆对这羊肉粉爱不释手，并说自己不常出门，花大价钱让他把粉送到自己的隐居处。陈朵问他要了那位婆婆的地址和地图就走了。我把这个地址要了过来。",
            category="intel"
        ))
        intel_manager.define_item(IntelItem(
            id="intel_xusi2",
            name="徐四的情报2",
            description="梅金凤...是全性的人。而且是四十年前就加入全性的...元老级人物。",
            category="intel"
        ))
        intel_manager.define_item(IntelItem(
            id="intel_cottage_location",
            name="小屋的位置",
            description="从万良才处获得的地址和地图，指向梅金凤婆婆的隐居小屋。这是陈朵明确前往的目的地。",
            category="intel"
        ))
        intel_manager.define_item(IntelItem(
            id="intel_laomeng_request",
            name="老孟的请求",
            description="西北临时工老孟在众人面前恳求：'我求求各位...能不能放陈朵一条生路...把她从药仙会带出来的，就是我。' 他透露了自己与陈朵的渊源，并希望任务目标改为活捉。",
            category="intel",
            related_ids=["bg_yaoxianhui"]  # 关联到药仙会背景情报
        ))
        intel_manager.define_item(IntelItem(
            id="bg_yaoxianhui",
            name="药仙会",
            description="一个追求极致蛊术的邪恶组织。他们收集49个婴儿，用已知的所有蛊毒以微妙的计量喂养，最后活下来的就是'蛊身圣童'。陈朵就是唯一的幸存者，从出生起就没有受过人类应有的教育。",
            category="intel",
            related_ids=["intel_laomeng_request"]
        ))
        intel_manager.define_item(IntelItem(
            id="intel_xialiujing",
            name="夏柳青的情报",
            description="全性元老夏柳青的讲述：'我来找金凤，来了个小姑娘什么都没说就要带金凤走。她一身蛊毒还蛮扎手...没想到这小姑娘还带来不少帮手，这些人水平不怎么样，可邪门的是人人都佩戴着法器。结果我不小心着了他们的道，金凤被他们用诡异的手段掳走了。'",
            category="intel"
        ))
        intel_manager.define_item(IntelItem(
            id="intel_xialiujing_request",
            name="夏柳青的请求",
            description="夏柳青对王震球说：'球儿，我这辈子没有正经传人，你算半个...还忽悠了我，你要还有良心...求求你，去把金凤救回来！'",
            category="intel",
            related_ids=["intel_xialiujing", "char_qiu_past"]
        ))
        intel_manager.define_item(IntelItem(
            id="intel_erzhuang_2",
            name="二壮的情报",
            description="各位，事情大条了。他们在城郊的工厂休息，除了陈朵，还确认了一个人的身份...黄涛，在公司的档案中，直到今天，判定都是普通人。",
            category="intel",
            related_ids=["clue_4"]
        ))
        intel_manager.define_item(IntelItem(
            id="char_team_trust",
            name="初步信任",
            description="临时工会议上，经过一番相互试探和博弈后，各方达成了一种微妙的共识：'我告诉你们吧，我很满意现在的负责人...所以你们华北的麻烦我并不关心。' 这是临时工之间建立起的、基于共同利益和相互理解的初步协作关系。",
            category="intel"
        ))

        # 线索类 (category="clue")
        intel_manager.define_item(IntelItem(
            id="clue_1",
            name="线索：非陈朵的创口",
            description="华中临时工提供：'陈朵的情报都是我个人的线人提供的，他已经被杀了！创口与记录中陈朵的手段不符。' 这表明陈朵可能有同伙，且行事风格与已知情报不同。",
            category="clue"
        ))
        intel_manager.define_item(IntelItem(
            id="clue_2",
            name="线索：护体法器",
            description="山村埋伏战中发现的细节：'对手有护体法器，身手一般（防御有恶意的攻击）'。袭击者自身实力不强，但装备精良。",
            category="clue"
        ))
        intel_manager.define_item(IntelItem(
            id="clue_3",
            name="线索：人佩戴法器",
            description="夏柳青对战时的发现：'这些帮手水平不怎么样，可邪门的是人人都佩戴着法器。' 暗示对方组织能够量产或大量配备法器。",
            category="clue",
            related_ids=["clue_2"]
        ))
        intel_manager.define_item(IntelItem(
            id="clue_4",
            name="线索：黄涛是普通人",
            description="二壮追踪发现：'黄涛，在公司的档案中，直到今天，判定都是普通人。' 但此人却出现在陈朵的同伙中，且能使用法器。这与'普通人无法运炁驱动法器'的常识矛盾。",
            category="clue",
            related_ids=["clue_2", "clue_3"]
        ))

        # 角色档案类 (category="character") - 用于解锁角色详细信息
        intel_manager.define_item(IntelItem(
            id="char_laoxiao_means",
            name="老肖的手段",
            description="在对抗突如其来的老鼠蛊群时，肖自在轻松化解了攻击。其手法凌厉高效，炁劲收放自如，展现出顶尖临时工的实力和对战斗的精准掌控。",
            category="character",
            related_target="xiaozizai"  # 关联到肖自在角色
        ))
        intel_manager.define_item(IntelItem(
            id="char_qiu_means",
            name="球的手段",
            description="王震球在战斗中展现出灵活多变的风格，手段花样百出，带着明显的游戏心态。但其战斗智商极高，善于观察和利用对手的特点。",
            category="character",
            related_target="wangzhenqiu"  # 关联到王震球角色
        ))
        intel_manager.define_item(IntelItem(
            id="char_qiu_past",
            name="球儿的过去",
            description="见到夏柳青时王震球自语：'真巧！肖哥，夏老头的手段超有趣，当年我为了和他学手段，差点就答应了加入全性呐。' 揭示了他曾与全性元老有过交集，并对各种异人手段有着狂热兴趣的过去。",
            category="character",
            related_target="wangzhenqiu"
        ))
        intel_manager.define_item(IntelItem(
            id="char_laomeng_means",
            name="老孟的手段",
            description="工厂战斗中应对蚊子蛊时展现的能力。其手段更偏向于防御、控制和沟通，与他对生命的慈悲态度一致，不喜杀伤。",
            category="character",
            related_target="laomeng"  # 关联到老孟角色
        ))
        intel_manager.define_item(IntelItem(
            id="intel_erzhuang_1",
            name="二壮的情报",
            description="老肖你手里拿的什么东西？\n（你心里：原来还有人在盯着他们...）\n随后手机发来提醒：不要打开陈朵留下的信。这群用蛊的人的东西，不要碰。",
            category="character"
        ))
        #任务类
        intel_manager.define_item(IntelItem(
            id="task_investigate_wan",
            name="调查万良才",
            description="根据徐四提供的情报，前往万良才的羊肉粉店进行调查。\n\n目标：\n- 找到万良才\n- 了解陈朵的目的\n- 获取相关线索",
            category="task",
            task_status="none"  # 初始状态
        ))
        
        intel_manager.define_item(IntelItem(
            id="task_jinfeng_cottage",
            name="前往金凤婆婆的小屋",
            description="根据从万良才处获得的地址，前往梅金凤婆婆隐居的小屋。\n\n目标：\n- 找到金凤婆婆\n- 调查陈朵的行动\n- 查明小屋发生的情况",
            category="task",
            task_status="none"
        ))
        
        intel_manager.define_item(IntelItem(
            id="task_chase_chenduo",
            name="追击陈朵",
            description="根据二壮提供的坐标，前往城郊工厂追捕陈朵。\n\n目标：\n- 找到陈朵\n- 查明她背后的组织\n- 活捉或消灭目标（根据临时工会议决定）",
            category="task",
            task_status="none"
        ))

# chat_system.rpy
init python:
    # 定义聊天消息类
    class ChatMessage:
        def __init__(self, sender_id, content, is_system=False, delay=0.0):
            self.sender_id = sender_id      # 发送者ID
            self.content = content          # 消息内容
            self.is_system = is_system      # 是否为系统消息（如"xxx已加入群聊"）
            self.delay = delay              # 消息显示前的延迟（秒）
            self.timestamp = ""             # 时间戳（可动态生成）
        
        # 获取发送者显示名称
        def get_sender_name(self):
            if self.sender_id == "player":
                return "你"
            elif self.sender_id in characters:
                return characters[self.sender_id].codename  # 使用角色代号
            else:
                return self.sender_id
    
    # 聊天群管理器
    class ChatGroup:
        def __init__(self, group_name="临时工任务群"):
            self.group_name = group_name
            self.messages = []              # 所有消息记录
            self.is_active = False          # 聊天窗口是否正在显示
            self.auto_advance = True        # 是否自动推进消息
        
        def add_message(self, sender_id, content, is_system=False, delay=0.0):
            """添加一条新消息"""
            msg = ChatMessage(sender_id, content, is_system, delay)
            # 简单的时间戳模拟
            import datetime
            msg.timestamp = datetime.datetime.now().strftime("%H:%M")
            self.messages.append(msg)
            return msg
        
        def clear(self):
            """清空聊天记录（用于开始新对话）"""
            self.messages = []
        
        def get_recent_messages(self, count=20):
            """获取最近N条消息"""
            return self.messages[-count:] if self.messages else []
    

init python:
    def start_chat_session(*message_list):
        """
        开始一个聊天会话
        参数格式: (sender_id, content, delay), ...
        """
        temp_worker_chat.clear()
        renpy.show_screen("chat_group_screen")
        
        for msg_data in message_list:
            if len(msg_data) == 2:
                sender, content = msg_data
                delay = 1.0
            else:
                sender, content, delay = msg_data
            
            if sender == "system":
                temp_worker_chat.add_message(sender, content, is_system=True, delay=delay)
            else:
                temp_worker_chat.add_message(sender, content, delay=delay)
            
            renpy.pause(delay)
    
    def add_chat_message(sender, content, delay=1.0):
        """在现有聊天窗口中添加新消息"""
        if sender == "system":
            temp_worker_chat.add_message(sender, content, is_system=True, delay=delay)
        else:
            temp_worker_chat.add_message(sender, content, delay=delay)
        
        renpy.pause(delay),



