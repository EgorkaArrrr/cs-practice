# Git Workshop Notes

## git diff vs git show vs git log
- git diff — показывает изменения между двумя версиями файла
- git show — показывает изменения в одном конкретном коммите
- git log — показывает историю всех коммитов

## git log -S и git blame
- git log -S "def" — ищет коммиты, где появлялось или исчезало слово "def"
- git blame — показывает, кто и в каком коммите изменил каждую строку файла

## git restore vs git restore --source
- git restore — возвращает файл к состоянию последнего коммита
- git restore --source=HEAD~2 — берёт файл из конкретного старого коммита

## git revert vs git reset --hard
- git revert — создаёт НОВЫЙ коммит, отменяющий изменения. Безопасно для опубликованного кода.
- git reset --hard — стирает коммит полностью. Опасно для опубликованного кода.
