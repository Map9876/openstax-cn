# -*- coding: utf-8 -*-
import json, re, sys
sys.path.insert(0, 'tools/translations')
from s050_core import block_map, set_nodes

slug = '6-3-processes-and-concurrency'
B = block_map(slug)
en = B['list-00004']['en']
def txt_nodes(en):
    return [p for p in re.split(r'(<[^>]+>)', en) if not p.startswith('<') and p.strip()]

T = txt_nodes(en)
L = {
 0: '先来先服务（FCFS）',
 1: '调度，也称先进先出（FIFO）：该算法先到达处理器的作业先执行。例如，假设有两个进程——进程 P',
 2: '1', 3: ' 执行时间为 3，进程 P', 4: '2', 5: ' 执行时间为 2。P',
 6: '1', 7: ' 与 P', 8: '2', 9: ' 的到达时间均为 t', 10: '0',
 11: '。系统将在 t', 12: '0', 13: ' 开始执行 P', 14: '1', 15: ' 并在 t', 16: '3',
 17: ' 完成，随后 P', 18: '2', 19: ' 从 t', 20: '3', 21: ' 运行至 t', 22: '5',
 23: '，如', 24: '图 6.22', 25: '所示。P', 26: '1', 27: ' 的等待时间为 0，P', 28: '2', 29: ' 的等待时间为 3。\n    ',
 30: '图 ', 31: '6.22',
 32: '进程 P', 33: '1', 34: ' 与 P', 35: '2', 36: ' 使用 FCFS 算法进行处理。（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
 37: '轮转调度（RR）',
 38: '：该算法广泛用于分时系统，旨在让每个进程获得均等的 CPU 份额以保证公平。其运作相对简单，但在需要高效处理大量进程的环境中十分有效。RR 调度的核心思想是为就绪队列中的每个进程分配固定时间片，通常称为',
 39: '时间量子',
 40: '（quantum）。CPU 调度程序循环遍历队列，为每个进程分配相当于 1 个时间量子的 CPU 时长。沿用上例，设时间量子为 2，则处理器先执行进程 P',
 41: '1', 42: ' 的一部分，再转到进程 P', 43: '2', 44: '，然后回到进程 P', 45: '1', 46: '（', 47: '图 6.23', 48: '）。\n    ',
 49: '图 ', 50: '6.23',
 51: '进程 P', 52: '1', 53: ' 与 P', 54: '2', 55: ' 使用 RR 算法进行处理。（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
 56: '最短完成时间优先（STCF）',
 57: '，也称最短作业优先（SJF）：该算法以最小化等待时间为最优目标，但要求处理器预先知道处理时间。在上例中，处理器会先运行 P',
 58: '2', 59: ' 再运行 P', 60: '1', 61: '，因为前者的执行时间更短。',
 62: '最短剩余处理时间（SRPT）',
 63: '：在 SRPT 中，每当有新到达的就绪作业剩余完成时间更短时，处理器就会重新分配给该作业。',
}
assert max(L) < len(T), (max(L), len(T))
M = {i: (L[i] if i in L else T[i]) for i in range(len(T))}
z = set_nodes(en, M)
z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
z = z.replace('aria-label="View Figure ', 'aria-label="查看图 ')
z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"',
           r'aria-label="点击放大图片：一张示意图，显示进程 P1（执行时间 = 3）、进程 P2（执行时间 = 2），以及时刻 t0、t3、t5。"', z, count=1)
z = re.sub(r'(data-alt=")[^"]*(")', r'\1一张示意图，显示进程 P1（执行时间 = 3）、进程 P2（执行时间 = 2），以及时刻 t0、t3、t5。\2', z, count=1)
z = re.sub(r'(?<![a-zA-Z-])(alt=")[^"]*(")', r'\1一张示意图，显示进程 P1（执行时间 = 3）、进程 P2（执行时间 = 2），以及时刻 t0、t3、t5。\2', z, count=1)
z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"',
           r'aria-label="点击放大图片：一张示意图，显示进程 P1（执行时间 = 3，已处理时间 = 2）、进程 P2（执行时间 = 2，已处理时间 = 2）、进程 P3（执行时间 = 3，已处理时间 = 1），以及时刻 t0、t2、t4、t5。"', z, count=1)
z = re.sub(r'(data-alt=")[^"]*(")', r'\1一张示意图，显示进程 P1（执行时间 = 3，已处理时间 = 2）、进程 P2（执行时间 = 2，已处理时间 = 2）、进程 P3（执行时间 = 3，已处理时间 = 1），以及时刻 t0、t2、t4、t5。\2', z, count=1)
z = re.sub(r'(?<![a-zA-Z-])(alt=")[^"]*(")', r'\1一张示意图，显示进程 P1（执行时间 = 3，已处理时间 = 2）、进程 P2（执行时间 = 2，已处理时间 = 2）、进程 P3（执行时间 = 3，已处理时间 = 1），以及时刻 t0、t2、t4、t5。\2', z, count=1)
open('/tmp/s050_63_l4.txt', 'w', encoding='utf-8').write(z)
print('written', len(z))
