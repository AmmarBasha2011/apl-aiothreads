"""مولّد تلقائياً — مكتبة aiothreads لـ APL.

مكتبة aiothreads للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiothreads، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOTHREADS_FUNCS = {
    "يوثريدس_ثريدس_باوند_ثريديد": "aiothreads.threads.BoundThreaded",
    "يوثريدس_ثريدس_ثريد_بول_استثناء": "aiothreads.threads.ThreadPoolException",
    "يوثريدس_ثريدس_ثريديد": "aiothreads.threads.Threaded",
    "يوثريدس_ثريدس_ثريديد_2": "aiothreads.threads.threaded",
    "يوثريدس_ثريدس_ثريديد_أساس": "aiothreads.threads.ThreadedBase",
    "يوثريدس_ثريدس_ثريديد_أساس_اسينك_استدعاء": "aiothreads.threads.ThreadedBase.async_call",
    "يوثريدس_ثريدس_ثريديد_أساس_تزامن_استدعاء": "aiothreads.threads.ThreadedBase.sync_call",
    "يوثريدس_ثريدس_ثريديد_سيبارات": "aiothreads.threads.ThreadedSeparate",
    "يوثريدس_ثريدس_ثريديد_سيبارات_2": "aiothreads.threads.threaded_separate",
    "يوثريدس_ثريدس_ثريديد_سيبارات_اسينك_استدعاء": "aiothreads.threads.ThreadedSeparate.async_call",
    "يوثريدس_ثريدس_شغّل_ين_يكسيكوتور": "aiothreads.threads.run_in_executor",
    "يوثريدس_جديد_ثريد_ثريد_استدعاء": "aiothreads.new_thread.ThreadCall",
    "يوثريدس_جديد_ثريد_شغّل_ين_جديد_ثريد": "aiothreads.new_thread.run_in_new_thread",
    "يوثريدس_كوراوتين_ويتير_انتظار_كوراوتين": "aiothreads.coroutine_waiter.wait_coroutine",
    "يوثريدس_كوراوتين_ويتير_تزامن_انتظار_كوراوتين": "aiothreads.coroutine_waiter.sync_wait_coroutine",
    "يوثريدس_كوراوتين_ويتير_تزامن_اويت": "aiothreads.coroutine_waiter.sync_await",
    "يوثريدس_كوراوتين_ويتير_كوراوتين_ويتير": "aiothreads.coroutine_waiter.CoroutineWaiter",
    "يوثريدس_كوراوتين_ويتير_كوراوتين_ويتير_انتظار": "aiothreads.coroutine_waiter.CoroutineWaiter.wait",
    "يوثريدس_كوراوتين_ويتير_كوراوتين_ويتير_بدء": "aiothreads.coroutine_waiter.CoroutineWaiter.start",
    "يوثريدس_مكرر_غلاف_تشانيل_كلوسيد": "aiothreads.iterator_wrapper.ChannelClosed",
    "يوثريدس_مكرر_غلاف_تشانيل_مهلة": "aiothreads.iterator_wrapper.ChannelTimeout",
    "يوثريدس_مكرر_غلاف_ديكوي_غلاف": "aiothreads.iterator_wrapper.DequeWrapper",
    "يوثريدس_مكرر_غلاف_ديكوي_غلاف_بوت": "aiothreads.iterator_wrapper.DequeWrapper.put",
    "يوثريدس_مكرر_غلاف_ديكوي_غلاف_جلب": "aiothreads.iterator_wrapper.DequeWrapper.get",
    "يوثريدس_مكرر_غلاف_فروم_ثريد_تشانيل": "aiothreads.iterator_wrapper.FromThreadChannel",
    "يوثريدس_مكرر_غلاف_فروم_ثريد_تشانيل_أغلق": "aiothreads.iterator_wrapper.FromThreadChannel.close",
    "يوثريدس_مكرر_غلاف_فروم_ثريد_تشانيل_بوت": "aiothreads.iterator_wrapper.FromThreadChannel.put",
    "يوثريدس_مكرر_غلاف_فروم_ثريد_تشانيل_جلب": "aiothreads.iterator_wrapper.FromThreadChannel.get",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف": "aiothreads.iterator_wrapper.QueueWrapper",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس": "aiothreads.iterator_wrapper.QueueWrapperBase",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس_انتظار_نوت_فول": "aiothreads.iterator_wrapper.QueueWrapperBase.wait_not_full",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس_بوت": "aiothreads.iterator_wrapper.QueueWrapperBase.put",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس_جلب": "aiothreads.iterator_wrapper.QueueWrapperBase.get",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس_واك_ويتيرس": "aiothreads.iterator_wrapper.QueueWrapperBase.wake_waiters",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف_انتظار_نوت_فول": "aiothreads.iterator_wrapper.QueueWrapper.wait_not_full",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف_بوت": "aiothreads.iterator_wrapper.QueueWrapper.put",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف_جلب": "aiothreads.iterator_wrapper.QueueWrapper.get",
    "يوثريدس_مكرر_غلاف_كويوي_غلاف_واك_ويتيرس": "aiothreads.iterator_wrapper.QueueWrapper.wake_waiters",
    "يوثريدس_مكرر_غلاف_ماك_كويوي": "aiothreads.iterator_wrapper.make_queue",
    "يوثريدس_مكرر_غلاف_مكرر_بروكسي": "aiothreads.iterator_wrapper.IteratorProxy",
    "يوثريدس_مكرر_غلاف_مكرر_غلاف": "aiothreads.iterator_wrapper.IteratorWrapper",
    "يوثريدس_مكرر_غلاف_مكرر_غلاف_أغلق": "aiothreads.iterator_wrapper.IteratorWrapper.close",
    "يوثريدس_مكرر_غلاف_مكرر_غلاف_انتظار_كلوسيد": "aiothreads.iterator_wrapper.IteratorWrapper.wait_closed",
}

AIOTHREADS_CONSTS = {
    "يوثريدس_ثريدس_ثريديد_يتيرابل_افتراضي_MAX_SIZE": "aiothreads.threads.THREADED_ITERABLE_DEFAULT_MAX_SIZE",
}

IMPORT_MODULES = ['aiothreads', 'aiothreads.coroutine_waiter', 'aiothreads.iterator_wrapper', 'aiothreads.new_thread', 'aiothreads.threaded_iterable', 'aiothreads.threads']
IMPORT_CHECK = r"(?<![\w.])(?:aiothreads)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOTHREADS_HELP = [
    "# aiothreads - مكتبة aiothreads للغة APL",
]

_AIOTHREADS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiothreads_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOTHREADS_CONSTS:
        return AIOTHREADS_CONSTS[word]
    if word in AIOTHREADS_FUNCS:
        return AIOTHREADS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOTHREADS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOTHREADS_TOKEN.sub(_aiothreads_replace, text)
