from astrbot.api.event import filter, AstrMessageEvent, MessageEventResult
from astrbot.api.star import Context, Star, register
import astrbot.api.message_components as Comp
import random

@register("astrbot_plugin_gay", "User", "随机生成 gay 指数", "1.0.0")
class GayPlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)

    @filter.command("gay")
    async def gay(self, event: AstrMessageEvent):
        '''查看当前gay数量'''
        num = random.randint(1, 100)
        chain = [
            Comp.At(qq=event.get_sender_id()),
            Comp.Plain(f" 是gay的概率为{num}%")
        ]
        yield event.chain_result(chain)
