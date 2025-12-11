init python:
    # 1. 定义角色类，用于存储所有角色信息
    class GameCharacter:
        def __init__(self, codename, realname, title, description, avatar_img, portrait_img, unlock_bg=None):
            self.codename = codename  # 代号，如“华东”
            self.realname = realname  # 真名，如“肖自在”
            self.title = title        # 头衔/描述，如“华东临时工”
            self.description = description # 详细档案描述
            self.avatar_img = avatar_img  # 聊天头像图片路径
            self.portrait_img = portrait_img # 解锁后的人物立绘/卡片图片
            self.unlock_bg = unlock_bg # 解锁时的全屏背景图（可选）
            self.unlocked_details = []

        def unlock_detail(self, detail_name, detail_text):
            """解锁一项角色具体信息，用于丰富卡面"""
            # 避免重复添加
            if detail_name not in [d[0] for d in self.unlocked_details]:
                self.unlocked_details.append((detail_name, detail_text))

# 2. 创建角色数据库字典，ID作为键，角色对象作为值
define characters = {
    # 主角 - “你”（张楚岚），默认已解锁
    "player": GameCharacter(
        codename = "你",
        realname = "张楚岚",
        title = "华北临时工·不摇碧莲",
        description = "心思缜密，为守护冯宝宝的秘密而行动。表面玩世不恭，实则重情重义。",
        avatar_img = "gui/avatar/player.png",
        portrait_img = "images/portraits/player_full.jpg",
        unlock_bg ="images/portraits/player_full.jpg"
    ),
    # 冯宝宝 - 默认已解锁
    "baobao": GameCharacter(
        codename = "冯宝宝",
        realname = "冯宝宝",
        title = "华北临时工·宝儿姐",
        description = "神秘的长生者，赤子之心，战力超群。是张楚岚誓要守护的人。",
        avatar_img = None,
        portrait_img = "images/portraits/baobao_full.jpg",
        unlock_bg = "images/portraits/baobao_full.jpg"
    ),
    # 华东临时工 - 肖自在 (初次见面显示“华东”)
    "xiaozizai": GameCharacter(
        codename = "华东",
        realname = "肖自在",
        title = "华东临时工·大慈大悲",
        description = "39岁，自称“有点残暴”。实力深不可测，有着独特的行事哲学和善恶观。生日时负责人会特意挑选任务为其“庆生”。",
        avatar_img = "gui/avatar/xiaozizai.png",
        portrait_img = "images/portraits/xiaozizai_full.jpg",
        unlock_bg = "images/portraits/xiaozizai_full.jpg"
    ),
    # 西南临时工 - 王震球 (初次见面显示“西南”)
    "wangzhenqiu": GameCharacter(
        codename = "西南",
        realname = "王震球",
        title = "西南临时工·球儿",
        description = "乐子人，追求刺激。曾为学术法差点加入全性。知识渊博，手段繁多，是个难缠的聪明人。",
        avatar_img = "gui/avatar/wangzhenqiu.png",
        portrait_img = "images/portraits/wangzhenqiu_full.jpg",
        unlock_bg = "images/portraits/wangzhenqiu_full.jpg"
    ),
    # 华中临时工 - 黑管儿
    "heiguaner": GameCharacter(
        codename = "华中",
        realname = "黑管儿",
        title = "华中临时工",
        description = "沉稳干练，拥有强大的个人线报网。提醒众人陈朵可能有同伙，创口与记录不符。",
        avatar_img = "gui/avatar/heiguaner.png",
        portrait_img = "images/portraits/heiguaner_full.jpg",
        unlock_bg = "images/portraits/heiguaner_full.jpg"
    ),
    # 西北临时工 - 老孟
    "laomeng": GameCharacter(
        codename = "西北",
        realname = "老孟",
        title = "西北临时工·禽兽师",
        description = "善良温和，是陈朵的“拯救者”。能用能力与动物沟通。此次任务目的是保护陈朵，希望给她一次机会。",
        avatar_img = "gui/avatar/laomeng.png",
        portrait_img = "images/portraits/laomeng_full.jpg",
        unlock_bg = "images/portraits/laomeng_full.jpg"
    ),
    # 东北临时工 - 高二壮
    "gaoerzhuang": GameCharacter(
        codename = "二壮",
        realname = "高二壮",
        title = "东北临时工·电子灵魂",
        description = "以网络和电子设备为存在形式的特殊临时工。提供关键情报支援，能实时监控现场。",
        avatar_img = "gui/avatar/gaoerzhuang.png",
        portrait_img = "images/portraits/gaoerzhuang_full.jpg",
        unlock_bg = "images/portraits/gaoerzhuang_full.jpg"
    ),
    # 追捕目标 - 陈朵
    "chenduo": GameCharacter(
        codename = "陈朵",
        realname = "陈朵",
        title = "蛊身圣童",
        description = "原药仙会蛊身圣童，后被公司收编为华南临时工。杀死负责人廖忠后叛逃，身世凄惨，寻求着属于自己的“选择”和“正常”。",
        avatar_img = "gui/avatar/chenduo.png",
        portrait_img = "images/portraits/chenduo_full.jpg",
        unlock_bg = "images/portraits/chenduo_full.jpg"
    ),
}

# 3. 定义次要角色（不需要解锁，直接使用真名）
define characters["xiaoliuqing"] = GameCharacter(
    codename = "夏柳青",
    realname = "夏柳青",
    title = "全性名宿",
    description = "全性元老，痴情于梅金凤。手段高强，称王震球为“半个传人”。",
    avatar_img = None,
    portrait_img = None,
    unlock_bg = None
)


# 这是一个智能对话函数，它会根据解锁状态返回正确的显示名称
init python:
    def smart_character_speaker(character_id):
        """
        根据角色ID和是否解锁，返回对话中应显示的名字。
        参数 character_id: 角色在 characters 字典中的键名。
        """
        char = characters.get(character_id)
        if not char:
            return "[角色数据缺失]"
        # 如果角色在已解锁列表中，或者该角色不需要解锁（如夏柳青），则显示真名
        if character_id in unlocked_characters or char.codename == char.realname:
            return char.realname
        else:
            return char.codename
        
    def add_to_unlocked(char_id):
        if char_id in characters and char_id not in unlocked_characters:
            unlocked_characters.append(char_id)
            # 可以在这里触发解锁特效，比如调用全屏解锁屏幕
            renpy.call_screen("show_character_unlock",character_id=char_id)
            
# 定义角色时使用这个函数来动态获取名称
define narrator = Character(None)
# 定义“你”（内心独白）的角色
define inner_voice = Character("你（内心）", color="#c0c0ff")

# 定义其他角色时，使用回调函数动态获取名字
define s = DynamicCharacter("smart_character_speaker('xiaozizai')", image="xiaozizai", color="#ff6666")
define q = DynamicCharacter("smart_character_speaker('wangzhenqiu')", image="wangzhenqiu", color="#ffcc00")
define g = DynamicCharacter("smart_character_speaker('heiguaner')", image="heiguaner", color="#66ccff")
define m = DynamicCharacter("smart_character_speaker('laomeng')", image="laomeng", color="#99cc66")
define z = DynamicCharacter("smart_character_speaker('gaoerzhuang')", image="gaoerzhuang", color="#cc99ff")
define c = DynamicCharacter("smart_character_speaker('chenduo')", image="chenduo", color="#00cc99")

# 定义主角的对话角色，名字固定显示为“你”
define p = Character("你", color="#4CAF50")
define b = Character("baobao", color="#e28597")
# 次要角色直接定义
define x = Character("夏柳青", color="#cc6666")

   


