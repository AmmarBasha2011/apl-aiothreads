Last updated: 2026-12-06

# مكتبة aiothreads للغة APL

مكتبة aiothreads للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiothreads`.

## التثبيت

```
عمار مكتبة تحميل aiothreads
```

أو من داخل مشروعك:

```apl
استورد aiothreads
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiothreads`، فلازم تكون متسطبة:

```
pip install aiothreads
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 43، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوثريدس_ثريدس_باوند_ثريديد` | `aiothreads.threads.BoundThreaded` | دالة |
| `يوثريدس_ثريدس_ثريد_بول_استثناء` | `aiothreads.threads.ThreadPoolException` | دالة |
| `يوثريدس_ثريدس_ثريديد` | `aiothreads.threads.Threaded` | دالة |
| `يوثريدس_ثريدس_ثريديد_2` | `aiothreads.threads.threaded` | دالة |
| `يوثريدس_ثريدس_ثريديد_أساس` | `aiothreads.threads.ThreadedBase` | دالة |
| `يوثريدس_ثريدس_ثريديد_أساس_اسينك_استدعاء` | `aiothreads.threads.ThreadedBase.async_call` | دالة |
| `يوثريدس_ثريدس_ثريديد_أساس_تزامن_استدعاء` | `aiothreads.threads.ThreadedBase.sync_call` | دالة |
| `يوثريدس_ثريدس_ثريديد_سيبارات` | `aiothreads.threads.ThreadedSeparate` | دالة |
| `يوثريدس_ثريدس_ثريديد_سيبارات_2` | `aiothreads.threads.threaded_separate` | دالة |
| `يوثريدس_ثريدس_ثريديد_سيبارات_اسينك_استدعاء` | `aiothreads.threads.ThreadedSeparate.async_call` | دالة |
| `يوثريدس_ثريدس_شغّل_ين_يكسيكوتور` | `aiothreads.threads.run_in_executor` | دالة |
| `يوثريدس_جديد_ثريد_ثريد_استدعاء` | `aiothreads.new_thread.ThreadCall` | دالة |
| `يوثريدس_جديد_ثريد_شغّل_ين_جديد_ثريد` | `aiothreads.new_thread.run_in_new_thread` | دالة |
| `يوثريدس_كوراوتين_ويتير_انتظار_كوراوتين` | `aiothreads.coroutine_waiter.wait_coroutine` | دالة |
| `يوثريدس_كوراوتين_ويتير_تزامن_انتظار_كوراوتين` | `aiothreads.coroutine_waiter.sync_wait_coroutine` | دالة |
| `يوثريدس_كوراوتين_ويتير_تزامن_اويت` | `aiothreads.coroutine_waiter.sync_await` | دالة |
| `يوثريدس_كوراوتين_ويتير_كوراوتين_ويتير` | `aiothreads.coroutine_waiter.CoroutineWaiter` | دالة |
| `يوثريدس_كوراوتين_ويتير_كوراوتين_ويتير_انتظار` | `aiothreads.coroutine_waiter.CoroutineWaiter.wait` | دالة |
| `يوثريدس_كوراوتين_ويتير_كوراوتين_ويتير_بدء` | `aiothreads.coroutine_waiter.CoroutineWaiter.start` | دالة |
| `يوثريدس_مكرر_غلاف_تشانيل_كلوسيد` | `aiothreads.iterator_wrapper.ChannelClosed` | دالة |
| `يوثريدس_مكرر_غلاف_تشانيل_مهلة` | `aiothreads.iterator_wrapper.ChannelTimeout` | دالة |
| `يوثريدس_مكرر_غلاف_ديكوي_غلاف` | `aiothreads.iterator_wrapper.DequeWrapper` | دالة |
| `يوثريدس_مكرر_غلاف_ديكوي_غلاف_بوت` | `aiothreads.iterator_wrapper.DequeWrapper.put` | دالة |
| `يوثريدس_مكرر_غلاف_ديكوي_غلاف_جلب` | `aiothreads.iterator_wrapper.DequeWrapper.get` | دالة |
| `يوثريدس_مكرر_غلاف_فروم_ثريد_تشانيل` | `aiothreads.iterator_wrapper.FromThreadChannel` | دالة |
| `يوثريدس_مكرر_غلاف_فروم_ثريد_تشانيل_أغلق` | `aiothreads.iterator_wrapper.FromThreadChannel.close` | دالة |
| `يوثريدس_مكرر_غلاف_فروم_ثريد_تشانيل_بوت` | `aiothreads.iterator_wrapper.FromThreadChannel.put` | دالة |
| `يوثريدس_مكرر_غلاف_فروم_ثريد_تشانيل_جلب` | `aiothreads.iterator_wrapper.FromThreadChannel.get` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف` | `aiothreads.iterator_wrapper.QueueWrapper` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس` | `aiothreads.iterator_wrapper.QueueWrapperBase` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس_انتظار_نوت_فول` | `aiothreads.iterator_wrapper.QueueWrapperBase.wait_not_full` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس_بوت` | `aiothreads.iterator_wrapper.QueueWrapperBase.put` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس_جلب` | `aiothreads.iterator_wrapper.QueueWrapperBase.get` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف_أساس_واك_ويتيرس` | `aiothreads.iterator_wrapper.QueueWrapperBase.wake_waiters` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف_انتظار_نوت_فول` | `aiothreads.iterator_wrapper.QueueWrapper.wait_not_full` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف_بوت` | `aiothreads.iterator_wrapper.QueueWrapper.put` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف_جلب` | `aiothreads.iterator_wrapper.QueueWrapper.get` | دالة |
| `يوثريدس_مكرر_غلاف_كويوي_غلاف_واك_ويتيرس` | `aiothreads.iterator_wrapper.QueueWrapper.wake_waiters` | دالة |
| `يوثريدس_مكرر_غلاف_ماك_كويوي` | `aiothreads.iterator_wrapper.make_queue` | دالة |
| `يوثريدس_مكرر_غلاف_مكرر_بروكسي` | `aiothreads.iterator_wrapper.IteratorProxy` | دالة |
| `يوثريدس_مكرر_غلاف_مكرر_غلاف` | `aiothreads.iterator_wrapper.IteratorWrapper` | دالة |
| `يوثريدس_مكرر_غلاف_مكرر_غلاف_أغلق` | `aiothreads.iterator_wrapper.IteratorWrapper.close` | دالة |
| `يوثريدس_مكرر_غلاف_مكرر_غلاف_انتظار_كلوسيد` | `aiothreads.iterator_wrapper.IteratorWrapper.wait_closed` | دالة |
| `يوثريدس_ثريدس_ثريديد_يتيرابل_افتراضي_MAX_SIZE` | `aiothreads.threads.THREADED_ITERABLE_DEFAULT_MAX_SIZE` | ثابت |
