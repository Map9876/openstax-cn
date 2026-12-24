# -*- coding: utf-8 -*-
"""S023: 13-chapter-review, 13-chapter-test, a-co-req-appendix-integer-powers-of-10, answer-key."""
import sys, json, os
sys.path.insert(0, 'tools/translations')
from s023_core import *

T(
 ('Chapter Review', '章节复习'),
 ('Chapter Test', '章节测试'),
 ('Section 13.1 Math and Art', '13.1 节 数学与艺术'),
 ('A | Co-Req Appendix: Integer Powers of 10', 'A | 配套附录：10 的整数次幂'),
 ('Nonnegative Integer Powers of 10', '10 的非负整数次幂'),
 ('Negative Integer Powers of 10', '10 的负整数次幂'),
 ('Multiplying Integers by Positive Powers of 10', '整数乘以 10 的正整数次幂'),
 ('Multiplying by Negative Powers of 10', '乘以 10 的负整数次幂'),
 ('Moving the Decimal Place', '移动小数点'),
 ('A person’s length from their belly button to the floor is 25 in. What is the person’s approximate height rounded to the nearest inch?', '一个人的肚脐到地面的距离为 25 英寸。此人的身高约是多少（精确到最接近的英寸）？'),
 ('The spiral seeds on a fruit mirror the Fibonacci sequence. If a row of the spiral contains 34 leaves, how many leaves would be found on the next larger spiral of seeds?', '某水果上的螺旋籽排列体现了斐波那契数列。若螺旋的一行有 34 片叶，则下一圈更大的螺旋上有多少片叶？'),
 ('The seeds on a sunflower mirror the Fibonacci sequence. If a circular layer on the sunflower contains 89 seeds, approximately how many seeds would be found on the next larger circular layer?', '向日葵上的籽排列体现了斐波那契数列。若向日葵的一圈有 89 粒籽，则下一圈更大的圆环上大约有多少粒籽？'),
 ('A term of the Fibonacci sequence is 17,711 and the previous term is 10,946. What is the following term of the sequence?', '斐波那契数列中某项为 17,711，前一项为 10,946。该数列的下一项是多少？'),
 ('The 35th term of the Fibonacci sequence is 9,227,465. Use the approximate value of', '斐波那契数列第 35 项为 9,227,465。利用'),
 ('of 1.618 to estimate the 34th term. Round your answer to the nearest whole number.', '的近似值 1.618 估算第 34 项。答案四舍五入到最接近的整数。'),
 ('A frame has dimensions of 16 in by 24 in. Calculate the ratio of the sides rounded to the nearest tenth and determine if the size approximates a golden rectangle.', '一个画框的尺寸为 16 英寸乘 24 英寸。计算两边之比（精确到十分位），并判断该尺寸是否近似黄金矩形。'),
 ('An average toilet uses 5 gal of water per flush. A high-efficiency toilet uses about 1.25 gal per flush. How much water would a household save in a month (30 days) if the toilet was flushed 6 times a day?', '普通马桶每次冲水用水 5 加仑，高效马桶每次约 1.25 加仑。若每天冲水 6 次，一个家庭一个月（30 天）可节约多少水？'),
 ('When washing dishes, leaving the faucet running utilizes about 15 gal every 5 minutes, whereas filling the sink and turning the faucet off except to rinse the dishes uses about 6 gal for washing a dishpan-sized load of dishes. How much water is saved by not leaving the faucet running if it takes 10 minutes to wash a dishpan-sized load of dishes each day for a year containing 30 days in each month?', '洗碗时让水龙头一直开着，每 5 分钟约耗水 15 加仑；而接满水槽、只在冲淋时开水，洗一盆碗约用 6 加仑。若每天花 10 分钟洗一盆碗，按每月 30 天、一年 12 个月计算，不让水龙头长流一年可节约多少水？'),
 ('Leaving the water running when washing your hands consumes about 4 gal of water, whereas turning the water off when lathering reduces the water used to 1 gal. How much water is saved in an apartment of 4 people in 6 months (180 days) if each person averages washing their hands twice a day?', '洗手时让水长流约耗水 4 加仑，而打肥皂时关掉水龙头可降至 1 加仑。若一套公寓住 4 人，每人平均每天洗手两次，6 个月（180 天）可节约多少水？'),
 ('How long would it take for an energy-saving light bulb to consume 1 kW of power if the bulb is rated at 2.5 W? Round your answer to the nearest hour.', '若节能灯泡额定功率为 2.5 W，消耗 1 kWh 电能需要多长时间？答案四舍五入到最接近的小时。'),
 ('How long would it take for a 60 W light bulb to consume 1 kW of power? Round your answer to the nearest hour.', '60 W 灯泡消耗 1 kWh 电能需要多长时间？答案四舍五入到最接近的小时。'),
 ('A portable fan uses about 40 W. How many kilowatt-hours are needed to run the fan during a 10-day trip if the fan is run for an average of 3.5 hours a day?', '一台便携风扇功率约 40 W。若 10 天行程中平均每天运行 3.5 小时，需要多少千瓦时电能？'),
 ('In a 2% solution of lidocaine, how many milligrams are there per milliliter?', '在 2% 的利多卡因溶液中，每毫升含多少毫克药物？'),
 ('You are prescribed a nebulizer solution to aid with asthma. If the solution is 0.7% w/v, what volume is needed to deliver a 7 mg dose?', '医生给你开了雾化溶液以缓解哮喘。若溶液浓度为 0.7%（质量/体积），要给出 7 mg 剂量需要多少体积？'),
 ('A prescription calls for a patient to receive 17 mg of a drug to be taken in oral form. If the pills are available in 3.4 mg, how many pills will the patient need daily?', '处方要求患者每日口服 17 mg 某药。若药片规格为 3.4 mg，患者每天需要服几片？'),
 ('A prescription calls for a patient to receive 9 mg daily of a drug to be taken daily for 10 days. If the pills are available in 2.25 mg, how many pills are needed to fill the prescription?', '处方要求患者每日服用 9 mg 某药，连服 10 天。若药片规格为 2.25 mg，配齐该处方共需多少片？'),
 ('A patient is prescribed 2 mg/kg of a drug to be delivered daily intramuscularly, divided into three doses. If the patient weighs 30 kg, how many milligrams of the drug is needed for each dose?', '医嘱规定患者每日肌注某药 2 mg/kg，分三次给药。若患者体重 30 kg，每次需多少毫克？'),
 ('A patient is prescribed 0.75 mg/kg of a drug to be delivered intramuscularly once per day. If the drug is available in 2.5 mg/mL and the patient weighs 63 kg, how many milliliters of the drug should be given per day?', '医嘱规定患者每日肌注某药一次，剂量 0.75 mg/kg。若药液浓度为 2.5 mg/mL，患者体重 63 kg，每天应注射多少毫升？'),
 ('Select the most representative sound registering 50 dB: airport gate noise, light rain on a car, dirt bike racing.', '选择最符合 50 分贝的声音：机场登机口噪声、轻雨打在汽车上、越野摩托车竞速。'),
 ('Select the most representative sound registering 100 dB: city traffic when in a car with windows rolled up, children playing on a school playground, professional sporting event such as football.', '选择最符合 100 分贝的声音：关窗车内听到的城市交通、学校操场上玩耍的儿童、橄榄球等职业体育赛事。'),
 ('What frequency range can teenagers typically hear but adults over 20 are often not able to hear?', '青少年通常能听见、而 20 岁以上成年人常听不见的频率范围是多少？'),
 ('What is three whole steps up from G', '从 G'),
 ('#', '♯'),
 ('?', '？'),
 ('What is one half-step down from F?', '比 F 低半音的音是什么？'),
 ('What is an octave above D', '比 D'),
 ('3', '3'),
 ('Given that the frequency of', '已知'),
 ('Given that the approximate frequency of', '已知'),
 (', what is the frequency of A', '的频率，求 A'),
 ('6', '6'),
 ('2', '2'),
 ('How many games would be played with 10 teams using a round-robin tournament?', '10 支队伍采用循环赛制共进行多少场比赛？'),
 ('How many games would be played with 25 teams using a round-robin tournament?', '25 支队伍采用循环赛制共进行多少场比赛？'),
 ('How many games would be played with 12 teams using a round-robin tournament?', '12 支队伍采用循环赛制共进行多少场比赛？'),
 ('How many games would be played with 4 teams using a single-elimination tournament?', '4 支队伍采用单败淘汰赛制共进行多少场比赛？'),
 ('How many games would be played with 9 teams using a single-elimination tournament?', '9 支队伍采用单败淘汰赛制共进行多少场比赛？'),
 ('A person’s length from their belly button to the floor is 3 ft 8 in, assuming the ratio is golden. What is the person’s approximate height rounded to the nearest inch?', '假设比例为黄金比，某人肚脐到地面的距离为 3 英尺 8 英寸。此人身高约是多少（精确到最接近的英寸）？'),
 ('The leaves on an invasive weed mirror the Fibonacci sequence. If a set of leaves on the plant contains 13 leaves, how many leaves would be found on the previous smaller set of leaves?', '一种入侵杂草的叶片排列体现了斐波那契数列。若一组叶片有 13 片，则前一组较小的叶片有多少片？'),
 ('The 14th term of the Fibonacci sequence is 377 and the 15th term is 610. What is the 13th term of the sequence?', '斐波那契数列第 14 项为 377，第 15 项为 610。第 13 项是多少？'),
 ('A fence has dimensions of 40 in by 25 in. Calculate the ratio of the sides rounded to the nearest tenth and determine if the size approximates a golden rectangle.', '一道围栏尺寸为 40 英寸乘 25 英寸。计算两边之比（精确到十分位），并判断该尺寸是否近似黄金矩形。'),
 ('An average toilet uses 5 gal of water per flush. A high-efficiency toilet uses about 1.25 gal per flush. How much water would a dorm save in an academic year (32 weeks) if the toilet was flushed 22 times a day?', '普通马桶每次冲水用水 5 加仑，高效马桶每次约 1.25 加仑。若每天冲水 22 次，一栋宿舍在一个学年（32 周）可节约多少水？'),
 ('When washing dishes, leaving the faucet running utilizes about 15 gal every 5 minutes, whereas filling the sink and turning the faucet off except to rinse the dishes uses about 5 gal for washing a dishpan-sized load of dishes. How much water is saved by not leaving the faucet running if it takes 10 minutes to wash a dishpan-sized load of dishes each day for a week?', '洗碗时让水龙头一直开着，每 5 分钟约耗水 15 加仑；而接满水槽、只在冲淋时开水，洗一盆碗约用 5 加仑。若每天花 10 分钟洗一盆碗，一周不让水龙头长流可节约多少水？'),
 ('How long would it take for a 75 W light bulb to consume 1 kW of power? Round your answer to the nearest hour.', '75 W 灯泡消耗 1 kWh 电能需要多长时间？答案四舍五入到最接近的小时。'),
 ('A phone charger uses about 20 W. How many kilowatt-hours are needed to use the charger during a month if the charger is used for an average of 1.5 hours a day?', '手机充电器功率约 20 W。若平均每天使用 1.5 小时，一个月需耗电多少千瓦时？'),
 ('A pharmacy has a 1 L bottle of 0.9% solution of sodium chloride. How many grams of sodium chloride are contained in the bottle?', '药房有一瓶 1 L 的 0.9% 氯化钠溶液。瓶中含多少克氯化钠？'),
 ('A prescription calls for a patient to receive 5.1 mg of a drug to be taken in oral form. If the pills are available in 1.7 mg, how many pills will the patient need daily?', '处方要求患者每日口服 5.1 mg 某药。若药片规格为 1.7 mg，患者每天需要服几片？'),
 ('A prescription calls for a patient to receive 7 mg daily of a drug to be taken daily for 7 days. If the pills are available in 1.75 mg, how many pills are needed to fill the prescription?', '处方要求患者每日服用 7 mg 某药，连服 7 天。若药片规格为 1.75 mg，配齐该处方共需多少片？'),
 ('A patient is prescribed 3.8 mg/kg of a drug to be delivered daily intramuscularly, divided into two doses. If the patient weighs 20 kg, how many milligrams of the drug are needed for each dose?', '医嘱规定患者每日肌注某药 3.8 mg/kg，分两次给药。若患者体重 20 kg，每次需多少毫克？'),
 ('Select the most representative decibel value for a college classroom with students working in groups: 10 dB, 30 dB, 50 dB.', '选择最能代表学生分组讨论的大学教室的分贝值：10 dB、30 dB、50 dB。'),
 ('What is typically the top frequency that adults over 20 can hear: 17 Hz, 170 Hz, 1,700 Hz, 17,000 Hz?', '20 岁以上成年人通常能听见的最高频率是多少：17 Hz、170 Hz、1,700 Hz、17,000 Hz？'),
 ('What note is three whole steps down from F', '比 F'),
 (', what is the approximate frequency of C', '的近似频率，求 C'),
 ('rounded to the nearest whole number?', '的近似频率（四舍五入到最接近的整数）？'),
 ('How many games would be played with 22 teams using a round-robin tournament?', '22 支队伍采用循环赛制共进行多少场比赛？'),
 ('How many games would be played with 7 teams using a round-robin tournament?', '7 支队伍采用循环赛制共进行多少场比赛？'),
 ('How many games would be played with 8 teams using a single-elimination tournament?', '8 支队伍采用单败淘汰赛制共进行多少场比赛？'),
 ('How many games would be played with 17 teams using a single-elimination tournament?', '17 支队伍采用单败淘汰赛制共进行多少场比赛？'),
 ('The', '该'),
 ('The phrase', '短语'),
 ('nonnegative integers', '非负整数'),
 ('refers to the set containing 0, 1, 2, 3, … and so on. In the expression', '指包含 0、1、2、3、…… 等数的集合。在表达式'),
 (', 10 is called the', '中，10 称为'),
 ('base', '底数'),
 (', and 5 is called the', '，5 称为'),
 ('exponent', '指数'),
 ('or', '或'),
 (', or', '，或'),
 ('power', '幂'),
 ('. The exponent 5 is telling us to multiply the base 10 by itself 5 times. So,', '。指数 5 表示将底数 10 自乘 5 次，即'),
 ('. By definition, any number raised to the 0 power is 1. So,', '。按定义，任何数的 0 次幂都是 1，即'),
 ('.', '。'),
 ('In the following table, there are several nonnegative integer powers of 10 that have been written as a product. Notice that higher exponents result in larger products. What do you notice about the number of zeros in the resulting product?', '下表中列出了几个写成乘积形式的 10 的非负整数次幂。注意指数越大，乘积越大。所得乘积中零的个数有什么规律？'),
 ('reciprocal', '倒数'),
 ('of a number is 1 divided by that number. For example, the reciprocal of 10 is', '是一个数除以该数所得的商 1。例如，10 的倒数是'),
 ('. We use negative exponents to indicate a reciprocal. For example,', '。我们用负指数表示倒数，例如'),
 ('. Similarly, any expression with a negative exponent can be written with a positive exponent by taking the reciprocal. Several negative powers of 10 have been simplified in the table that follows. What do you notice about the number of zeros in the denominator (bottom) of each fraction?', '。类似地，任何带负指数的式子都可通过取倒数改写为正指数。下表示出了若干化简后的 10 的负整数次幂。各分数分母（下方）中零的个数有什么规律？'),
 ('That’s right! The number of zeros is the same as the positive version of the power each time.', '没错！每次零的个数都与该幂对应正指数的数值相同。'),
 ('In the following table, we will write the same powers of 10 as decimals. Count the number of decimal places to the right of the decimal point. What do you notice?', '下表中把这些 10 的幂写成小数。数一数小数点右侧的小数位数，你发现了什么？'),
 ('Did you know that the distance from the sun to Earth is over 90 million miles? This value can be represented as 90,000,000, or we can write it as a product:', '你知道太阳到地球的距离超过 9000 万英里吗？这个数可写作 90,000,000，也可写成乘积：'),
 (', which is actually a more compact way of writing 90 million. Notice that the power of 7 reflects the number of zeros in 90 million. Several products of positive integers and powers of 10 are given in the table that follows. Notice that the number of zeros is the same as the exponent except in one case.', '，这是表示 9000 万更简洁的方式。注意 7 次幂反映了 9000 万中零的个数。下表给出若干正整数与 10 的幂的乘积。除一种情形外，零的个数与指数相同。'),
 ('As we have seen, negative powers of 10 are decimals. Several products of positive integers and powers of 10 are given in the table below. Notice that multiplying an integer by 10 raised to a negative integer power results in a smaller number than you started with. Also, the number of decimal places to the right of the decimal point is the same as the exponent except in one case.', '如上所述，10 的负整数次幂是小数。下表给出若干正整数与 10 的幂的乘积。注意整数乘以 10 的负整数次幂，结果比原数小；除一种情形外，小数点右侧的小数位数与指数的绝对值相同。'),
 ('A helpful shortcut when multiplying a number by a power of 10 is to “move the decimal point.” The following table shows several powers of 10, both positive and negative. Compare the location of the decimal point in the original number to the location of the decimal point in the product. How has it changed?', '一个数乘以 10 的幂时，一个简便方法是“移动小数点”。下表列出若干正、负指数的 10 的幂。比较原数与乘积中小数点的位置，它发生了怎样的变化？'),
)

TITLES = {
 '13-chapter-review': '章节复习',
 '13-chapter-test': '章节测试',
 'a-co-req-appendix-integer-powers-of-10': 'A | 配套附录：10 的整数次幂',
}

# short pages: apply dictionary to their blocks
for s in list(TITLES) + ['answer-key']:
    d = load(s)
    out = {}
    from s015_core import prose_nodes
    for b in d['blocks']:
        parts, idx = prose_nodes(b['en'])
        for i in idx:
            t = parts[i].strip()
            assert t == '&nbsp;' or t in DICT, (s, b['id'], t)
            parts[i] = t if t == '&nbsp;' else DICT[t]
        out[b['id']] = ''.join(parts)
    if s == 'answer-key':
        for b in d['blocks']:
            out[b['id']] = b['en']
        save(s, '答案', out)
    else:
        save(s, TITLES[s], out)
