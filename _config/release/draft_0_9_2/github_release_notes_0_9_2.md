<!-- krinik-game: 3.2.0 CL-386452 -->
## Krinik Mod Pack 0.9.2 · Conan Exiles Enhanced 3.2.0 (CL-386452)

### Русский

Требуется Conan Exiles Enhanced 3.2.0 (CL-386452). Для игры 3.1.1 остаётся доступна сборка 0.9.1. Перед обновлением сохраните копию папки `ConanSandbox/Saved`.

- Для игры 3.2.0 обновлена таблица характеристик предметов в LegitReligious. Добавлены пути к вступительному ролику, по которым его ищет новая версия игры.
- Вкладки «Таланты» и «Хар-ки» теперь открывает сама игра. Категории талантов снова можно переключать мышью и клавишами Shift+Q и Shift+E. После повышения уровня новые очки видны без перезапуска. [Обсуждение талантов](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/issues/54)
- В окне выбора имени кнопка «Готово» оставляет больше места для подсказки Enter.
- В Ironlight можно выбрать занятие на русском языке для ночи, дня и вечера. Исправлен сброс выбранного занятия на «ничего». После обновления заново назначьте занятия, которые сбросились раньше. [Обсуждение Ironlight](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/issues/55)
- После ошибки установщика лаунчер предупреждает о неполной установке и предлагает повторить её или удалить сборку. При повторной установке по списку файлов лаунчер сверяет содержимое папки и скачивает недостающее. Прежняя папка сохраняется рядом с новой с окончанием «.previous-…».

Закройте игру. Сначала [обновите лаунчер до 1.2.0](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/tag/launcher-v1.2.0), затем нажмите «Обновить сборку». При первой установке запустите [KrinikConanLauncher.exe](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/download/v0.9.2/KrinikConanLauncher.exe) и нажмите «Установить сборку». Для ручной установки скачайте все части архива ({{ARCHIVE_SIZE}}) в одну папку и распакуйте первую часть Krinik_Mod_Pack_0_9_2.zip.001 с помощью 7-Zip.

**Известные ограничения**

На тестовом компьютере с GeForce RTX 5070 Ti при выводе 3840 × 2160, с DLSS и без генерации кадров, средняя частота на полёте по миру составила 47,3 кадра/с. Показатель 1% low составил 18,3 кадра/с. За 175 секунд 118 кадров заняли 50 мс или больше. При перемещении возможны рывки.

В настройках администратора Pickup+ недоступны два списка. Игра также сообщает об ошибках загрузки команд чата Emberlight и объединения отдельных таблиц модов. Эти сообщения были и в 3.1.1. Все 66 пакетов загрузились в одиночной игре. Сетевой режим и совместимость старых сохранений не проверялись. Причины вылета DirectX 12 и отсутствия NPC в некоторых лагерях пока не установлены. Окно отзыва может открываться с задержкой в первый раз.

### English

Requires Conan Exiles Enhanced 3.2.0 (CL-386452). Pack 0.9.1 remains available for game 3.1.1. Back up `ConanSandbox/Saved` before updating.

- LegitReligious uses the 3.2.0 item stat table. The pack now supplies the short intro at the paths the game looks up.
- The game now opens its own Knowledge and Attributes panels. Switch Knowledge categories with the mouse or Shift+Q and Shift+E. New points appear after levelling up without restarting the game.
- The Russian name confirmation button uses a shorter label to leave room for the Enter prompt.
- Ironlight now recognizes Russian activity names for night, day and evening. If a previous selection reverted to Nothing, assign it again after updating.
- If the installer reports a partial installation, the launcher offers recovery or removal. When reinstalling from the file manifest, it checks the existing files and downloads missing data. The old folder is preserved next to the new one with a “.previous-…” suffix.

Close the game. [Update the launcher to 1.2.0](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/tag/launcher-v1.2.0) first, then choose Update mod pack. For a fresh install, run [KrinikConanLauncher.exe](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/download/v0.9.2/KrinikConanLauncher.exe) and choose Install mod pack. For manual installation, place all archive parts ({{ARCHIVE_SIZE_EN}}) in one folder and extract Krinik_Mod_Pack_0_9_2.zip.001 with 7-Zip.

**Known limitations**

On a GeForce RTX 5070 Ti at 3840 × 2160 output with DLSS and frame generation off, our 175-second fly-through averaged 47.3 FPS with an 18.3 FPS 1% low. We measured 118 frames at 50 ms or longer. Stutter is possible during travel.

Two Pickup+ admin selectors are unavailable. The game also logs errors for Emberlight chat commands and some mod table merges, as it did on 3.1.1. All 66 mod packages loaded in single-player. Online play and existing saves were not tested. The pack uses Russian in game. The reported DirectX 12 crash and empty camps remain under investigation. The feedback panel may be slow on first use.
