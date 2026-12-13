| [🇩🇪<br>**Deutsch**](README.md) | [🇬🇧<br>**English**](README.en.md) | [🇳🇱<br>**Nederlands**](README.nl.md) | [🇫🇷<br>**Français**](README.fr.md) | [🇪🇸<br>**Español**](README.es.md) | 🇷🇸<br>**Српски** |
|:-:|:-:|:-:|:-:|:-:|:-:|

[![Претплати се на YouTube](https://img.shields.io/badge/YouTube-%D0%9F%D1%80%D0%B5%D1%82%D0%BF%D0%BB%D0%B0%D1%82%D0%B8%20%D1%81%D0%B5-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@meinesmartewelt?sub_confirmation=1)
[![Facebook](https://img.shields.io/badge/Facebook-%D0%9F%D1%80%D0%B0%D1%82%D0%B8-1877F2?logo=facebook&logoColor=white)](https://www.facebook.com/meinesmartewelt)
[![Instagram](https://img.shields.io/badge/Instagram-%D0%9F%D1%80%D0%B0%D1%82%D0%B8-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/meinesmartewelt)
[![TikTok](https://img.shields.io/badge/TikTok-%D0%9F%D1%80%D0%B0%D1%82%D0%B8-000000?logo=tiktok&logoColor=white)](https://www.tiktok.com/@meinesmartewelt)
[![Blog](https://img.shields.io/badge/Blog-%D0%A7%D0%B8%D1%82%D0%B0%D1%98-3b6642)](https://meinesmartewelt.de)
[![Подржи](https://img.shields.io/badge/%D0%9F%D0%BE%D0%B4%D1%80%D0%B6%D0%B8-Linktree-ed8c2a)](https://meinesmartewelt.de/linktree)

<p align="center"><img src="https://raw.githubusercontent.com/Meine-smarte-Welt/matter_manager/main/docs/images/matter-manager-banner.webp" alt="Matter Manager" width="420"></p>

# Matter Manager за Home Assistant

📖 **Детаљан чланак са упутством (на немачком):** [Matter Manager für Home Assistant на Meine smarte Welt](https://meinesmartewelt.de/matter-manager-home-assistant/)

> **Ово је скраћена верзија.** Потпуна документација налази се у [немачкој README датотеци](README.md) (и на [енглеском](README.en.md)). Овај текст није проверио изворни говорник. Интеграција и картица подржавају српски на ћирилици (`sr`) и на латиници (`sr-Latn`) – превод из pull request-а #9.

Управљајте Matter уређајима без напуштања Home Assistant-а: уређаји, батерије, ажурирања фирмвера, мреже (fabrics, multi-admin), повезивања (bindings) и Matter сервер у једној картици на контролној табли – као HACS интеграција.

## Ново у 1.3.1

- **Проверено (више није експериментално):** мрежна карта, приказ и пребацивање функција, слике уређаја, уклањање fabric везе, поруке за Notification Center (повратне информације „ради” за 1.3.0, без отворених грешака).
- И даље експериментално: Bindings, додавање уређаја, дељење са другим екосистемом, ставка бочне траке, српски.
- Тестирано само са пробним подацима и повратним информацијама заједнице.

## Ново у 1.3.0

- **Мишљење директно из картице:** поред сваке функције која још није потврђена стоји наранџаста ознака **„Експериментално”**. Пређите мишем преко ње (на телефону додирните): **✓** = ради, **✕** = пријави грешку. Након вашег мишљења ознака на том месту нестаје – до следеће верзије.
- **Категорија „Подешавања”** (раније „Сервер”, и даље зупчаник): нови одељак **Мишљење и жеље** са листом свих експерименталних функција и одељком **„Meine smarte Welt”**.
- **Српски** (латиница и ћирилица) у интеграцији, картици и текстовима за Notification Center – захваљујући pull request-у #9.
- **Notification Center је подразумевано искључен:** укључите га у **Подешавања → Notification Center** или у дијалогу **Конфигуриши**.
- **Исправљено:** са српском латиницом картица је приказивала ћирилицу.
- Тестирано само са симулираним подацима и у headless прегледачу, не на правом хардверу.

## Инсталација

1. HACS → три тачке → **Прилагођени репозиторијуми** → `https://github.com/Meine-smarte-Welt/matter_manager`, категорија **Integration**.
2. Инсталирајте **Matter Manager** и поново покрените Home Assistant.
3. **Подешавања → Уређаји и услуге → Додај интеграцију → Matter Manager** и унесите адресу Matter сервера (нпр. `ws://core-matter-server:5580/ws`).
4. Картица се аутоматски региструје: `type: custom:matter-manager-card`.

## Експерименталне функције и мишљење

Све функције су активне. Оно што још није потврђено на правом хардверу носи ознаку **„Експериментално”**. Потпуна листа са корацима за тестирање налази се у [EXPERIMENTELL.md](EXPERIMENTELL.md) (на немачком) и у картици под **Подешавања → Мишљење и жеље**. Пошаљите мишљење преко **✓ / ✕**, отворите [issue](https://github.com/Meine-smarte-Welt/matter_manager/issues) (без приступних података, IP адреса и имена) или користите [систем тикета](https://meinesmartewelt.de/meine-tickets).

## Приватност

Картица ништа не шаље сама од себе. **✓** прво приказује шта ће бити послато (пројекат, верзија, кључ функције, верзија Home Assistant-а) и шаље то на `https://feedback.meinesmartewelt.de/` тек након „Пошаљи”. **✕** и дугмад за мишљење и жеље отварају страницу feedback.meinesmartewelt.de у прозору – **страница се учитава тек након клика**. Које функције сте већ оценили, картица памти у вашим корисничким подацима Home Assistant-а (кључ `matter_manager_feedback`).

## Позната ограничења

- Верзија 1.3.0 тестирана је само са симулираним подацима, не на правом хардверу. Детаљи: [немачка README датотека](README.md#bekannte-einschränkungen).
- Нови текстови у 1.3.0 на српском нису проверени од стране изворних говорника.

## Лиценца

MIT
