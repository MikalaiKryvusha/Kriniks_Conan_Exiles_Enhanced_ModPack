## Krinik Conan Launcher 1.2.1

### Русский

Если у вас установлена сборка 0.9.2, нажмите «Обновить лаунчер». Переустанавливать сборку не нужно. Для первой установки [скачайте лаунчер](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/download/launcher-v1.2.1/KrinikConanLauncher.exe) и нажмите «Установить сборку».

Лаунчер проверяет, все ли файлы из списка есть в выпуске. Если файла не хватает, лаунчер предложит скачать полный архив. Если архива нет, он покажет имя недостающего файла. В выпусках без общего архива он скачивает файлы по списку и соединяет части крупных файлов. При установке 0.9.2 по списку файлов лаунчер 1.2.1 сохраняется в папке сборки и запускается с ярлыка.

При запуске из PowerShell 7 установщик мог остановиться с ошибкой `Get-FileHash`. Исправил загрузку модулей Windows PowerShell.

Незавершённые загрузки по списку теперь хранятся в папке `.krinik-downloads` внутри папки игры. После обрыва связи нажмите «Установить сборку» или «Обновить сборку» ещё раз. Можно продолжить загрузку, которую вы начали в 1.2.0.

В [сборке 0.9.2 для игры 3.2.0](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/tag/v0.9.2) остались все семь частей архива. После установки из архива обновите лаунчер с 1.2.0 до 1.2.1. [Руководство пользователя в PDF](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/download/launcher-v1.2.1/Krinik-Conan-3.2.0-guide.pdf) описывает оба способа установки и восстановление после обрыва связи.

### English

If you already have pack 0.9.2, choose Update launcher. You can keep your installed pack. For a fresh install, [download the launcher](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/download/launcher-v1.2.1/KrinikConanLauncher.exe) and choose Install mod pack.

The launcher checks that every file in the release manifest is available. If a file is missing, it offers to download the full archive. If there is no archive, it shows the missing file name. It can install releases without a full archive by downloading individual files and joining split files. When you install 0.9.2 from the manifest, the pack folder and desktop shortcut keep launcher 1.2.1.

Fixed a `Get-FileHash` error that could interrupt installation when starting the launcher from PowerShell 7.

Partial downloads for manifest-based installations now live in `.krinik-downloads` in the game folder. After reconnecting, choose Install mod pack or Update mod pack again. You can resume a transfer started in 1.2.0.

[Pack 0.9.2 for game 3.2.0](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/tag/v0.9.2) still includes all seven archive parts. After a manual installation, update the bundled launcher from 1.2.0 to 1.2.1. The [updated PDF guide in Russian](https://github.com/MikalaiKryvusha/Kriniks_Conan_Exiles_Enhanced_ModPack/releases/download/launcher-v1.2.1/Krinik-Conan-3.2.0-guide.pdf) covers both installation methods and how to resume downloads.
