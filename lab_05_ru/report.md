# Отчёт по lab_05_ru

## Русский (ru)

| Модель | WER | CER | Аудио, с | Инференс, с | RTF | Устройство | Точность | Декодирование |
|---|---:|---:|---:|---:|---:|---|---|---|
| large-v3-turbo | 0,053555 (800/14938) | 0,014791 (1355/91608) | 8993,82 | 1492,62 | 0,165960 | cuda | int8 | `language=ru, beam_size=5` |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,137769 (2058/14938) | 0,056174 (5146/91608) | 8993,82 | 5705,13 | 0,634339 | cpu | float32 | `target_lang=ru-RU, mode=offline` |
| ai-sage/GigaAM-v4 / rnnt | 0,080265 (1199/14938) | 0,044079 (4038/91608) | 8993,82 | 528,03 | 0,058710 | cuda | float16 | `revision=rnnt, language=ru` |

### Пять наибольших WER Nemotron (ru)

| ID (строка) | WER Nemotron | Эталон | Whisper | Nemotron | GigaAM | Объяснение |
|---|---:|---|---|---|---|---|
| 1811 (676) | 1,090909 (12/11) | стандарт 802.11n работает на обоих частотах - 2.4 ггц и 5.0 ггц | Стандарт 802.11n работает на обоих частотах 2.4 ГГц и 5.0 ГГц. | Стандарт восемьсот два точка одиннадцатьн работает на обоих частотах два точка четыре гига и пять точка ноль гигатц. | стандарт восемьсот два одиннадцать n работает на обоих частотах два четыре гигагерца и пять ноль гигагерц | Числа и обозначение стандарта записаны словами; «ГГц» искажено. |
| 1811 (773) | 1,000000 (11/11) | стандарт 802.11n работает на обоих частотах - 2.4 ггц и 5.0 ггц | Стандарт 802.11n работает на обоих частотах 2.4 ГГц и 5.0 ГГц. | Стандарт вас семьсот два точка одиннадцатьN работает на обоих частотах два четыре гига и пять ноль гГ. | стандарт восемьсот два одиннадцать n работает на обоих частотах два и четыре гигерца и пять и ноль гигагерца | Числа и обозначение стандарта записаны словами; есть искажения в «802» и «ГГц». |
| 1928 (251) | 0,733333 (11/15) | к 1976 году было восстановлено 30% мачу-пикчу работы по реставрации продолжаются и по сей день | К 1976 году было восстановлено 30% Мачу-Пикчу. Работы по реставрации продолжаются и по сей день. | К тысяча девятьсот семьдесят шесть году было восстановлено тридцать процентов матчу Пикчу работи по реставрації продорожаются и по сей день. | к тысяча девятьсот семьдесят шестому году было восстановлено тридцать процентов мачу пикчу работы по реставрации продолжаются и по сей день | Год и процент записаны словами; «Мачу-Пикчу» и несколько русских слов искажены. |
| 1850 (208) | 0,684211 (13/19) | это обеспечит его обратную совместимость с 802.11a 802.11b и 802.11g при условии что у базовой станции есть двойной приемник | Это обеспечит его обратную совместимость с 802.11a, 802.11b и 802.11g при условии, что у базовой станции есть двойной приемник. | Это обеспечит его обратно совместимость с восемьсот два одиннадцать A восемьсот два одиннадцать B и восемьсот два одиннадцать Г при условии, что у базовой станции есть двойной приемник. | это обеспечит его обратную совместимость с восемьсот два одиннадцать a восемьсот два одиннадцать b и восемьсот два одиннадцать g при условии что у базовой станции есть двойной приемник | Обозначения 802.11a/b/g развёрнуты в слова; «обратную» заменено на «обратно». |
| 1850 (144) | 0,631579 (12/19) | это обеспечит его обратную совместимость с 802.11a 802.11b и 802.11g при условии что у базовой станции есть двойной приемник | Это обеспечит его обратную совместимость с 802.11a, 802.11b и 802.11g при условии, что у базовой станции есть двойной приемник. | Это обеспечит его обратную совместимость с восемьсот два одиннадцать A восемьсот два одиннадцать B и восемьсот два одиннадцать G при условии, что у базовой станции есть двойной приемник. | это обеспечит его обратную совместимость с восемьсот два одиннадцатьa восемьсот два одиннадцать b и восемьсот два одиннадцать g при условии что у базовой станции есть двойной приемник | Обозначения 802.11a/b/g развёрнуты в слова. |

## Английский (en)

| Модель | WER | CER | Аудио, с | Инференс, с | RTF | Устройство | Точность | Декодирование |
|---|---:|---:|---:|---:|---:|---|---|---|
| large-v3-turbo | 0,052364 (751/14342) | 0,021992 (1541/70070) | 6387,90 | 1182,77 | 0,185158 | cuda | int8 | `language=en, beam_size=5` |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,113304 (1625/14342) | 0,063108 (4422/70070) | 6387,90 | 2385,63 | 0,373461 | cpu | float32 | `target_lang=en-US, mode=offline` |
| ai-sage/GigaAM-v4 / rnnt | 0,083949 (1204/14342) | 0,048109 (3371/70070) | 6387,90 | 361,58 | 0,056604 | cuda | float16 | `revision=rnnt, language=en` |

### Пять наибольших WER Nemotron (en)

| ID (строка) | WER Nemotron | Эталон | Whisper | Nemotron | GigaAM | Объяснение |
|---|---:|---|---|---|---|---|
| 1811 (326) | 1,272727 (14/11) | the 802.11n standard operates on both the 2.4ghz and 5.0ghz frequencies | The 802.11n standard operates on both the 2.4GHz and 5.0GHz frequencies. | The eight oh two point eleven N standard operates on both the two point four GHC and five point zero GHC frequencies. | the eight oven n standard operates on both the two point four ghc and five zero ghc frequencies | Обозначения частот и стандарта развёрнуты в слова; GHz распознано как GHC. |
| 1850 (194) | 1,000000 (21/21) | this will allow it to be backwards compatible with 802.11a 802.11b and 802.11g provided that the base station has dual radios | This will allow it to be backwards compatible with 802.11A, 802.11B, and 802.11G, provided that the base station has dual radios. | This will allow it to be backwards compatible with eight zero two point one one a eight zero two point one one b and eight zero two point one one g provided that the base station has dual radios. | this will allow it to be backwards compatible with eight zero two point one one award one b and eight zero two point one g provided that the base station has dual radios | Обозначения 802.11a/b/g развёрнуты в слова. |
| 1805 (168) | 0,666667 (8/12) | scotturb bus 403 travels regularly to sintra stopping at cabo da roca | Scottport bus 403 travels regularly to Sentra, stopping at Cabo de Roca. | Scoport Passport Three Travers regularly to Sinter, stopping at Kabu The Roka. | scotboard bus borrowed three travers regularly to centra stopping at cabo de roca | Искажены название перевозчика, номер автобуса и топонимы. |
| 1791 (175) | 0,583333 (7/12) | do not deface the site by marking or scratching graffiti into structures | Do not deface the site by marking or scratching graffiti into structures. | You know, they faces a sight by marking or scratching, graffiting into structures. | do not deface the site by marking or scratching graffiti into structures | Начало фразы и слово graffiti распознаны с ошибками. |
| 1972 (5) | 0,533333 (8/15) | many people don't think about them as dinosaurs because they have feathers and can fly | Many people don't think about them as dinosaurs because they have feathers and can fly. | Maybe so in capacity measinosaurs because they have feathers and can fly. | many people don't think about them as dinosaurs because they have feathers and can fly | Первая часть фразы слита и искажена; конец распознан верно. |

## Оборудование и версии ПО

| Сведение | Значение |
|---|---|
| Модель GPU, модель CPU, объём RAM и VRAM | неизвестны |
| Устройства запусков | CUDA: Whisper и GigaAM; CPU: Nemotron |
| ОС, Python, версии библиотек и CUDA | неизвестны |
| Версия нормализатора | 1 |
| Ревизии моделей | GigaAM: `rnnt`; Whisper и Nemotron: неизвестны |
