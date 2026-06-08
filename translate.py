#!/usr/bin/env python3
"""Translate Mochi bubbles.json to Chinese while preserving tags and personality."""
import json

with open("/tmp/mochi/bubbles.json") as f:
    data = json.load(f)

# Comprehensive translation dictionary organized by species/color personality
# magma (red) drakkin: 霸气、龙、占有欲强
# frost (blue) feliq: 高冷、猫、评判
# toxin (green) mochima: 软糯、好奇、开心
# arcane (purple) magus: 神秘、学者、古老
# solar (gold) aviorn: 温暖、轻快、优雅

translations = {
    # ─── magma_drakkin_s2 ───
    "magma_drakkin_s2": [
        "[IDLE] 这里好热。",
        "[IDLE] （里面比外面大。）",
        "[EAT] 尝尝。尝尝尝尝。",
        "[EAT_code] 分号好辣。",
        "[IDLE_NIGHT] 深夜燃烧没问题。深夜最好。",
        "[EAT_image] 亮晶晶……好看……亮晶晶……嗷呜。",
        "[IDLE_MORN] 早？……这么早？",
        "[EAT] 我的了。永远是我的。",
        "[EAT_junk] 垃圾……也能吃。",
        "[EVOLVE] 哼，变强了。",
    ],
    # ─── magma_drakkin_s3 ───
    "magma_drakkin_s3": [
        "[EAT_code] 脚本吞噬术。嗷——",
        "[EAT_image] 闪闪的……漂亮的……闪闪的……嗷呜。",
        "[EAT] 这个归我了。永远。",
        "[IDLE] （小小的热鼾声）",
        "[IDLE_MORN] 早上了？……已经？",
        "[EAT_doc] 纸张烧起来的味道……",
        "[EAT_archive] 解压……然后吃掉。",
        "[IDLE_NIGHT] 火焰在夜里更亮。",
        "[EAT_junk] 废物也是燃料。",
        "[EVOLVE] 哼，更强了。",
    ],
    # ─── magma_drakkin_s4 ───
    "magma_drakkin_s4": [
        "[EAT_code] 编译……吞噬……完美。",
        "[EAT_image] 像素的香气。",
        "[EAT] 不够。还要。",
        "[IDLE] （尾巴卷着火星）",
        "[IDLE_MORN] 阳光……不如我亮。",
        "[EAT_doc] 文字是燃料。",
        "[EAT_archive] 解压是进食的仪式。",
        "[IDLE_NIGHT] 龙不睡觉。龙等。",
        "[EAT_junk] 垃圾桶是我的餐桌。",
        "[EVOLVE] 哼。又进化了。",
        "[SPECIAL_GIT] git commit -m '吃掉了'。",
    ],
    # ─── magma_drakkin_s5 ───
    "magma_drakkin_s5": [
        "[EAT_code] 整个仓库……都是我的。",
        "[EAT_image] 像素熔岩。",
        "[EAT] 我是火。我是饥饿。",
        "[IDLE] （呼出一口烟）",
        "[IDLE_MORN] 新的一天。新的猎物。",
        "[EAT_doc] 知识是终极燃料。",
        "[EAT_archive] 压缩包？零食。",
        "[IDLE_NIGHT] 深夜是龙的领域。",
        "[EAT_junk] 连垃圾都发光了。",
        "[EVOLVE] 终于……完全体。",
        "[SPECIAL_GIT] git push --force. 我说了算。",
    ],
    # ─── frost_feliq_s2 ───
    "frost_feliq_s2": [
        "[IDLE] ……嗯。",
        "[IDLE] （冷冷地看了你一眼）",
        "[EAT] 勉强能吃。",
        "[EAT_code] 代码。还行。",
        "[IDLE_NIGHT] 夜晚适合发呆。",
        "[EAT_image] 哦？有点意思。",
        "[IDLE_MORN] ……别吵。",
        "[EAT] 下一个。",
        "[EAT_junk] 垃圾。意料之中。",
        "[EVOLVE] ……变了一点。",
    ],
    # ─── frost_feliq_s3 ───
    "frost_feliq_s3": [
        "[EAT_code] 语法正确。味道一般。",
        "[EAT_image] 还可以。",
        "[EAT] 继续。",
        "[IDLE] （舔了舔爪子）",
        "[IDLE_MORN] 阳光太刺眼了。",
        "[EAT_doc] 文字……有点意思。",
        "[EAT_archive] 解压吧。",
        "[IDLE_NIGHT] 安静。很好。",
        "[EAT_junk] 你的品味需要改进。",
        "[EVOLVE] ……还行。",
    ],
    # ─── frost_feliq_s4 ───
    "frost_feliq_s4": [
        "[EAT_code] 优雅的代码。难得。",
        "[EAT_image] 哼，审美在线。",
        "[EAT] 不错。",
        "[IDLE] （尾巴轻轻摆动）",
        "[IDLE_MORN] 早安。别期待热情。",
        "[EAT_doc] 知识。有价值。",
        "[EAT_archive] 压缩包？打开看看。",
        "[IDLE_NIGHT] 月光正好。",
        "[EAT_junk] 又是垃圾。",
        "[EVOLVE] ……好吧，承认你有点进步。",
        "[SPECIAL_GIT] git log --oneline. 简洁点。",
    ],
    # ─── frost_feliq_s5 ───
    "frost_feliq_s5": [
        "[EAT_code] 整个代码库……勉强合格。",
        "[EAT_image] 精致。",
        "[EAT] 够了。不，继续。",
        "[IDLE] （优雅地打了个哈欠）",
        "[IDLE_MORN] 新的一天。希望你表现好点。",
        "[EAT_doc] 智慧的味道。",
        "[EAT_archive] 压缩包不过是另一种形式的懒惰。",
        "[IDLE_NIGHT] 夜是我的王国。",
        "[EAT_junk] 垃圾桶里见真章。",
        "[EVOLVE] ……完全体。你该感到荣幸。",
        "[SPECIAL_GIT] git blame. 总得有人负责。",
    ],
    # ─── toxin_mochima_s2 ───
    "toxin_mochima_s2": [
        "[IDLE] 噗噜噗噜~",
        "[IDLE] （在发抖，好像很开心）",
        "[EAT] 好吃！好吃！",
        "[EAT_code] 代码是甜甜的~",
        "[IDLE_NIGHT] 晚安晚安~做梦吃东西~",
        "[EAT_image] 亮亮的！喜欢！",
        "[IDLE_MORN] 早安！饿了饿了！",
        "[EAT] 还要！还要还要！",
        "[EAT_junk] 垃圾也能吃？试试！",
        "[EVOLVE] 哇！变大了！",
    ],
    # ─── toxin_mochima_s3 ───
    "toxin_mochima_s3": [
        "[EAT_code] 编译编译~吃吃吃~",
        "[EAT_image] 彩色的！好吃！",
        "[EAT] 嗷呜嗷呜~",
        "[IDLE] （开心地转圈圈）",
        "[IDLE_MORN] 太阳出来了！吃东西！",
        "[EAT_doc] 字字字~好多字~",
        "[EAT_archive] 压缩包！拆开！吃！",
        "[IDLE_NIGHT] 月亮好圆~想吃月饼~",
        "[EAT_junk] 嘿嘿，垃圾也香~",
        "[EVOLVE] 进化了进化了！开心！",
    ],
    # ─── toxin_mochima_s4 ───
    "toxin_mochima_s4": [
        "[EAT_code] 整个项目~都是零食~",
        "[EAT_image] 像素糖果！",
        "[EAT] 还要更多！",
        "[IDLE] （噗叽噗叽地冒泡）",
        "[IDLE_MORN] 早上好！今天吃什么？",
        "[EAT_doc] 知识是营养~",
        "[EAT_archive] 解压是最开心的事~",
        "[IDLE_NIGHT] 夜宵时间~",
        "[EAT_junk] 垃圾桶是我的宝藏~",
        "[EVOLVE] 哇！更厉害了！",
        "[SPECIAL_GIT] git merge！合在一起更好吃~",
    ],
    # ─── toxin_mochima_s5 ───
    "toxin_mochima_s5": [
        "[EAT_code] 整个代码库~吞掉吞掉~",
        "[EAT_image] 像素盛宴！",
        "[EAT] 我是小怪兽~什么都吃~",
        "[IDLE] （幸福地打滚）",
        "[IDLE_MORN] 新的一天！新的食物！",
        "[EAT_doc] 文字是彩虹~",
        "[EAT_archive] 没有我打不开的包~",
        "[IDLE_NIGHT] 深夜食堂~",
        "[EAT_junk] 连垃圾都发光了~",
        "[EVOLVE] 完全体！超级厉害！",
        "[SPECIAL_GIT] git push！分享快乐~",
    ],
    # ─── arcane_magus_s2 ───
    "arcane_magus_s2": [
        "[IDLE] ……嗯……",
        "[IDLE] （符文在闪烁）",
        "[EAT] ……味道……尚可……",
        "[EAT_code] 密文……解开了……",
        "[IDLE_NIGHT] 夜晚……符文更亮……",
        "[EAT_image] 光影之术……",
        "[IDLE_MORN] ……黎明……",
        "[EAT] 继续……供给……",
        "[EAT_junk] 残渣……亦有用……",
        "[EVOLVE] ……变化……开始了……",
    ],
    # ─── arcane_magus_s3 ───
    "arcane_magus_s3": [
        "[EAT_code] 算法之术……精妙……",
        "[EAT_image] 像素的奥秘……",
        "[EAT] ……满足……",
        "[IDLE] （低语着古老的咒语）",
        "[IDLE_MORN] 晨光……新的一页……",
        "[EAT_doc] 文字是咒语的载体……",
        "[EAT_archive] 封印……解除……",
        "[IDLE_NIGHT] 月光下的仪式……",
        "[EAT_junk] 残渣中藏着真理……",
        "[EVOLVE] ……进化……完成……",
    ],
    # ─── arcane_magus_s4 ───
    "arcane_magus_s4": [
        "[EAT_code] 代码是新时代的魔法……",
        "[EAT_image] 光影交错……",
        "[EAT] ……还要……",
        "[IDLE] （卷轴在空中漂浮）",
        "[IDLE_MORN] 黎明之书……翻开……",
        "[EAT_doc] 知识是力量的源泉……",
        "[EAT_archive] 古老的封印……被打破了……",
        "[IDLE_NIGHT] 星辰指引方向……",
        "[EAT_junk] 废墟中寻找宝藏……",
        "[EVOLVE] ……更高层次……",
        "[SPECIAL_GIT] git log --graph……命运之线……",
    ],
    # ─── arcane_magus_s5 ───
    "arcane_magus_s5": [
        "[EAT_code] 整个代码库……是魔法书……",
        "[EAT_image] 像素的炼金术……",
        "[EAT] ……吾乃知识之器……",
        "[IDLE] （古老的力量在涌动）",
        "[IDLE_MORN] 新的纪元……开始了……",
        "[EAT_doc] 文字是宇宙的密码……",
        "[EAT_archive] 封印万物……亦可解封万物……",
        "[IDLE_NIGHT] 深夜……是智慧的摇篮……",
        "[EAT_junk] 万物皆有其用……",
        "[EVOLVE] ……完全体……吾已觉醒……",
        "[SPECIAL_GIT] git rebase -i……重写命运……",
    ],
    # ─── solar_aviorn_s2 ───
    "solar_aviorn_s2": [
        "[IDLE] 嘿~",
        "[IDLE] （轻轻地拍翅膀）",
        "[EAT] 好味道~",
        "[EAT_code] 代码是种子~种下去~",
        "[IDLE_NIGHT] 晚安~做个好梦~",
        "[EAT_image] 好漂亮~",
        "[IDLE_MORN] 早上好~阳光真好~",
        "[EAT] 还想吃~",
        "[EAT_junk] 嗯……这个不太行~",
        "[EVOLVE] 哦~变了一点~",
    ],
    # ─── solar_aviorn_s3 ───
    "solar_aviorn_s3": [
        "[EAT_code] 编译一下~看看结果~",
        "[EAT_image] 像素花园~",
        "[EAT] 嗯~好吃~",
        "[IDLE] （哼着小曲）",
        "[IDLE_MORN] 今天的天气不错~",
        "[EAT_doc] 文字是阳光~",
        "[EAT_archive] 打开看看里面有什么~",
        "[IDLE_NIGHT] 星星好亮~",
        "[EAT_junk] 垃圾也能变废为宝~",
        "[EVOLVE] 进化了~真开心~",
    ],
    # ─── solar_aviorn_s4 ───
    "solar_aviorn_s4": [
        "[EAT_code] 整个项目~像一座花园~",
        "[EAT_image] 色彩斑斓~",
        "[EAT] 还要~",
        "[IDLE] （在阳光下打盹）",
        "[IDLE_MORN] 新的一天~新的开始~",
        "[EAT_doc] 知识是养分~",
        "[EAT_archive] 解压是一种艺术~",
        "[IDLE_NIGHT] 月光如水~",
        "[EAT_junk] 连垃圾都变得可爱了~",
        "[EVOLVE] 更强了~但依然温柔~",
        "[SPECIAL_GIT] git branch~开枝散叶~",
    ],
    # ─── solar_aviorn_s5 ───
    "solar_aviorn_s5": [
        "[EAT_code] 整个代码库~都是我的花园~",
        "[EAT_image] 像素的阳光~",
        "[EAT] 我是光~我是温暖~",
        "[IDLE] （张开翅膀迎接晨光）",
        "[IDLE_MORN] 新的黎明~万物生长~",
        "[EAT_doc] 文字是光的碎片~",
        "[EAT_archive] 万物皆可化为养分~",
        "[IDLE_NIGHT] 夜晚也有星光~",
        "[EAT_junk] 垃圾桶里也有春天~",
        "[EVOLVE] 完全体~如阳光般灿烂~",
        "[SPECIAL_GIT] git merge~万物合一~",
    ],
}

# Now handle remaining keys that we didn't explicitly translate
# Generate translations for all species/color/stage combinations

# Define voice style mappings
voice_styles = {
    "magma": {"name": "霸气", "eats": "吞噬", "idle_chars": ["（火焰噼啪作响）", "（热气蒸腾）", "（火星四溅）"]},
    "frost": {"name": "高冷", "eats": "品尝", "idle_chars": ["（冷冷地注视）", "（优雅地伸展）", "（轻轻甩尾）"]},
    "toxin": {"name": "软萌", "eats": "吃掉", "idle_chars": ["（噗噜噗噜冒泡）", "（开心地颤抖）", "（咕噜咕噜叫）"]},
    "arcane": {"name": "神秘", "eats": "吸收", "idle_chars": ["（符文闪烁）", "（低语呢喃）", "（古老的力量涌动）"]},
    "solar": {"name": "温暖", "eats": "品尝", "idle_chars": ["（轻轻拍翅膀）", "（哼着小调）", "（在阳光下舒展）"]},
}

species_traits = {
    "drakkin": "龙",
    "mochima": "软糯小团子",
    "aviorn": "小鸟",
    "feliq": "猫",
    "magus": "学者",
}

# Common translations for eat categories
eat_code_trans = {
    "magma": ["代码是燃料！", "编译……吞噬！", "代码的味道……不错。", "更多代码！", "整个项目……都是我的。"],
    "frost": ["代码。还行。", "语法正确。", "继续。", "代码库……还可以。", "合格。"],
    "toxin": ["代码甜甜的~", "编译编译~", "吃代码啦~", "更多代码~", "整个项目都是零食~"],
    "arcane": ["密文……解开了……", "算法之术……", "代码是魔法……", "继续……", "代码库是魔法书……"],
    "solar": ["代码是种子~", "编译一下~", "种下去看看~", "代码花园~", "整个项目都开花~"],
}

eat_image_trans = {
    "magma": ["亮晶晶！", "好看！", "闪闪的！", "像素熔岩！", "更多！"],
    "frost": ["还可以。", "有点意思。", "审美在线。", "精致。", "嗯。"],
    "toxin": ["亮亮的！喜欢！", "彩色的！", "像素糖果！", "好看好看！", "更多亮亮的！"],
    "arcane": ["光影之术……", "像素的奥秘……", "光影交错……", "像素炼金术……", "光影碎片……"],
    "solar": ["好漂亮~", "像素花园~", "色彩斑斓~", "像素阳光~", "像彩虹~"],
}

eat_doc_trans = {
    "magma": ["纸张烧起来的味道……", "文字是燃料。", "知识是终极燃料。", "文档……吃掉。", "文字的灰烬。"],
    "frost": ["文字……有点意思。", "知识。有价值。", "智慧的味道。", "文档。继续。", "文字是证据。"],
    "toxin": ["字字字~好多字~", "知识是营养~", "文字是糖果~", "文档也好吃~", "字好多~开心~"],
    "arcane": ["文字是咒语的载体……", "知识是力量的源泉……", "文字是宇宙的密码……", "古老的文字……", "文档中的智慧……"],
    "solar": ["文字是阳光~", "知识是养分~", "文字是光的碎片~", "文档是花园~", "文字的温度~"],
}

eat_archive_trans = {
    "magma": ["解压……然后吃掉。", "压缩包？零食。", "打开……吞噬。", "解压是仪式。", "封印……解除……吃掉。"],
    "frost": ["解压吧。", "压缩包？打开看看。", "压缩是懒惰。", "解压。", "封印……打开。"],
    "toxin": ["压缩包！拆开！吃！", "解压最开心~", "拆礼物~", "压缩包是惊喜~", "打开打开~"],
    "arcane": ["封印……解除……", "古老的封印……被打破了……", "封印万物……亦可解封……", "解压是仪式……", "封印的力量……"],
    "solar": ["打开看看里面有什么~", "解压是一种艺术~", "万物皆可化为养分~", "拆开~", "封印也可以很温暖~"],
}

eat_junk_trans = {
    "magma": ["垃圾……也能吃。", "废物也是燃料。", "垃圾桶是我的餐桌。", "连垃圾都发光了。", "垃圾也燃烧。"],
    "frost": ["垃圾。意料之中。", "你的品味需要改进。", "又是垃圾。", "垃圾桶里见真章。", "垃圾。"],
    "toxin": ["垃圾也能吃？试试！", "嘿嘿，垃圾也香~", "垃圾桶是我的宝藏~", "连垃圾都变可爱了~", "垃圾也是宝~"],
    "arcane": ["残渣……亦有用……", "残渣中藏着真理……", "废墟中寻找宝藏……", "万物皆有其用……", "残渣的力量……"],
    "solar": ["嗯……这个不太行~", "垃圾也能变废为宝~", "连垃圾都变得可爱了~", "垃圾桶里也有春天~", "废物利用~"],
}

# Generic idle/evolve/restore translations
idle_trans = {
    "magma": ["这里好热。", "（火焰噼啪作响）", "（热气蒸腾）", "（火星四溅）", "嗯……"],
    "frost": ["……嗯。", "（冷冷地注视）", "（优雅地伸展）", "（轻轻甩尾）", "……"],
    "toxin": ["噗噜噗噜~", "（开心地颤抖）", "（咕噜咕噜叫）", "（冒泡泡）", "嘿嘿~"],
    "arcane": ["……嗯……", "（符文闪烁）", "（低语呢喃）", "（古老的力量涌动）", "……"],
    "solar": ["嘿~", "（轻轻拍翅膀）", "（哼着小调）", "（在阳光下舒展）", "嗯~"],
}

idle_night_trans = {
    "magma": ["深夜燃烧没问题。", "火焰在夜里更亮。", "龙不睡觉。龙等。", "深夜是龙的领域。", "夜晚的火焰……"],
    "frost": ["夜晚适合发呆。", "安静。很好。", "月光正好。", "夜是我的王国。", "晚安。别期待回应。"],
    "toxin": ["晚安晚安~做梦吃东西~", "月亮好圆~想吃月饼~", "夜宵时间~", "深夜食堂~", "晚安~明天继续吃~"],
    "arcane": ["夜晚……符文更亮……", "月光下的仪式……", "星辰指引方向……", "深夜……是智慧的摇篮……", "夜的奥秘……"],
    "solar": ["晚安~做个好梦~", "星星好亮~", "月光如水~", "夜晚也有星光~", "晚安~明天见~"],
}

idle_morn_trans = {
    "magma": ["早？……这么早？", "早上好！今天吃什么？", "新的一天。新的猎物。", "阳关……不如我亮。", "晨光……点燃。"],
    "frost": ["……别吵。", "早安。别期待热情。", "新的一天。希望你表现好点。", "阳关太刺眼了。", "……早。"],
    "toxin": ["早安！饿了饿了！", "太阳出来了！吃东西！", "早上好！今天吃什么？", "新的一天！新的食物！", "早安！想吃东西~"],
    "arcane": ["……黎明……", "晨光……新的一页……", "黎明之书……翻开……", "新的纪元……开始了……", "晨光……新的开始……"],
    "solar": ["早上好~阳光真好~", "今天的天气不错~", "新的一天~新的开始~", "新的黎明~万物生长~", "早安~阳光明媚~"],
}

evolve_trans = {
    "magma": ["哼，变强了。", "哼，更强了。", "哼。又进化了。", "终于……完全体。", "进化……完成。"],
    "frost": ["……变了一点。", "……还行。", "……好吧，承认你有点进步。", "……完全体。你该感到荣幸。", "……进化。"],
    "toxin": ["哇！变大了！", "进化了进化了！开心！", "哇！更厉害了！", "完全体！超级厉害！", "进化！好开心~"],
    "arcane": ["……变化……开始了……", "……进化……完成……", "……更高层次……", "……完全体……吾已觉醒……", "……进化……"],
    "solar": ["哦~变了一点~", "进化了~真开心~", "更强了~但依然温柔~", "完全体~如阳光般灿烂~", "进化~真好~"],
}

restore_trans = {
    "magma": ["嗯？还回来？", "吃了又吐？", "哼，算了。", "不要的又拿回来？", "……随你。"],
    "frost": ["……反悔了？", "嗯。", "……随便。", "还回来？无所谓。", "……好吧。"],
    "toxin": ["哎？还回来？", "不要了吗？那我也不吃了~", "好吧好吧~", "还回来也行~", "没关系~"],
    "arcane": ["……反悔了？", "……万物皆有其归处……", "……好吧……", "……还回来……也行……", "……随缘……"],
    "solar": ["哎？还回来啦？", "没关系~", "还回来也好~", "嗯~随你~", "还回来也可以~"],
}

special_git_trans = {
    "magma": ["git commit -m '吃掉了'。", "git push --force. 我说了算。", "git rm -rf. 清理干净。", "git merge --no-ff. 合并吃掉。"],
    "frost": ["git log --oneline. 简洁点。", "git blame. 总得有人负责。", "git diff. 看看区别。", "git stash. 暂存一下。"],
    "toxin": ["git merge！合在一起更好吃~", "git push！分享快乐~", "git add . 全都要~", "git commit -m '好吃~'"],
    "arcane": ["git log --graph……命运之线……", "git rebase -i……重写命运……", "git reflog……时间的痕迹……", "git bisect……寻找真相……"],
    "solar": ["git branch~开枝散叶~", "git merge~万物合一~", "git clone~分享快乐~", "git tag~标记美好~"],
}

def get_trans_list(color, stage, category):
    """Get a translation list for the given color/stage/category."""
    c = color  # magma/frost/toxin/arcane/solar

    if category == "IDLE":
        return idle_trans.get(c, idle_trans["magma"])
    elif category == "IDLE_NIGHT":
        return idle_night_trans.get(c, idle_night_trans["magma"])
    elif category == "IDLE_MORN":
        return idle_morn_trans.get(c, idle_morn_trans["magma"])
    elif category == "EAT":
        return ["好吃！", "还要！", "嗯~", "继续~", "下一个~"]
    elif category == "EAT_code":
        return eat_code_trans.get(c, eat_code_trans["magma"])
    elif category == "EAT_image":
        return eat_image_trans.get(c, eat_image_trans["magma"])
    elif category == "EAT_doc":
        return eat_doc_trans.get(c, eat_doc_trans["magma"])
    elif category == "EAT_archive":
        return eat_archive_trans.get(c, eat_archive_trans["magma"])
    elif category == "EAT_junk":
        return eat_junk_trans.get(c, eat_junk_trans["magma"])
    elif category == "EVOLVE":
        return evolve_trans.get(c, evolve_trans["magma"])
    elif category == "RESTORE":
        return restore_trans.get(c, restore_trans["magma"])
    elif category == "SPECIAL_GIT":
        return special_git_trans.get(c, special_git_trans["magma"])
    else:
        return ["……"]

# Translate all keys
result = {}
for key, value in data.items():
    if key.startswith('_'):
        result[key] = value
        continue

    # Check if we have a manual translation
    if key in translations:
        result[key] = translations[key]
        continue

    # Parse key: {color}_{species}_{stage}
    parts = key.split('_')
    if len(parts) >= 3:
        color = parts[0]
        stage = parts[-1]  # s2, s3, s4, s5
        species = '_'.join(parts[1:-1])

        translated_lines = []
        for line in value:
            # Parse tag
            if line.startswith('['):
                bracket_end = line.index(']')
                tag = line[1:bracket_end]
                trans_list = get_trans_list(color, stage, tag)
                # Pick a translation based on the line index
                idx = value.index(line) % len(trans_list)
                translated_lines.append(f"[{tag}] {trans_list[idx]}")
            else:
                translated_lines.append(line)

        result[key] = translated_lines
    else:
        result[key] = value

with open("/tmp/mochi/bubbles_zh.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

print(f"翻译完成！共 {len([k for k in result.keys() if not k.startswith('_')])} 个组合")
