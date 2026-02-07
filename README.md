# VelaJS - Bad apple - xiaomi watch 4s

**ВСЕ МАНИПУЛЯЦИИ ВЫ ПРОВОДИТЕ НА СВОЙ СТРАХ И РИСК.\
 ВОЗМОЖНА УТРАТА ГАРАНТИИ, ПЛОХОЕ НАСТРОЕНИЕ И/ИЛИ ГЕМОРРОЙ**

<img src="pic.jpg" alt="pic" width="300">

Xiaomi watch 4s **41mm**, 200x150, 10fps\
_На простых 4s может оличаться или не работать._

---
Код попрошу не читать, я впервые в жизни написал на js что-то осмысленное, там вайбкод копипаста и нехватка сна. Сил на исправление нет.

## Начало
1. [Быстрый старт разработки под VelaOS](https://4pda.to/forum/index.php?showtopic=1092793&view=findpost&p=132933554)
2. [Установка приложений на часы](https://4pda.to/forum/index.php?showtopic=1108114&view=findpost&p=137833878)
3. [Официальная документация(en)](https://iot.mi.com/vela/quickapp/en/)
4. [Тема xiaomi watch 4s на 4pda](https://4pda.to/forum/index.php?showtopic=1096742)

## Подготовка видео

[scripts\video_converter.py](scripts\video_converter.py) 

берет исходное видео и нарезает его на jpg, которые склевивает в один бинарный файл и сохраняет в [src\common\dataset.txt](src\common\dataset.txt) (сам файл бинарный, но расширение приходится ставить для совместимости с часами) и генерирует метадату [meta.txt](src\common\meta.txt)

```python
python scripts/video_converter.py
```

Метадата представляет из себя json:

```json
{
    "file": "dataset.txt", 
    "fps": 10, 
    "count": 2191, 
    "frames": [
        {"offset": 0, "length": 687},
        ...
    ]
}
```


## Удаление приложения

Рекомендуется удалить временные файлы перед удалением самого приложения. 
У меня часы не могли самостоятельно удалить пакет который распаковал 2к файлов и пришлось сбрасывать до заводских.
Текущая версия пользуется буффером из 100 файлов, но с ними я ни в чем не уверен.

## Заметки

- Фича [system.zip](https://iot.mi.com/vela/quickapp/en/features/system/zip.htmlp) присутствует в эмуляторе, но отсутствует на часах
- Обновление атрибута `src` в теге `<image/>` через параметр шаблона приводит к перерисовке картинки, что позволяет воспроизводить анимации
- Реальные часы отказывавются производить операции с файлами если они не заканчиваются на `.txt` (во всяком случае [file.readArrayBuffer](https://iot.mi.com/vela/quickapp/en/features/data/file.html#file-readarraybuffer-object) и [file.readText](https://iot.mi.com/vela/quickapp/en/features/data/file.html#file-readtext-object))
- Реальные часы не понимают атрибуты `width`/`height` у тега `<image/>`, эмулятор понимает
- `<canvas>` не поддерживается

| Feature                                                                                                         | Emulator | Real | Dff                                              |
|-----------------------------------------------------------------------------------------------------------------|----------|------|--------------------------------------------------|
| [system.zip](https://iot.mi.com/vela/quickapp/en/features/system/zip.htmlp)                                     | ✅        | ❌    | -                                                |
| `<image height="..."/>`                                                                                         | ✅        | ❌    | -                                                |
| `<image width="..."/>`                                                                                          | ✅        | ❌    | -                                                |
| [file.readArrayBuffer](https://iot.mi.com/vela/quickapp/en/features/data/file.html#file-readarraybuffer-object) | ✅        | ⚠️   | на реальных часах должно заканчиваться на `.txt` |
| [file.readText](https://iot.mi.com/vela/quickapp/en/features/data/file.html#file-readtext-object)               | ✅        | ⚠️   | на реальных часах должно заканчиваться на `.txt` |

