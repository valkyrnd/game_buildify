---
name: archify
description: >-
  Проектирует структуру проекта, границы модулей и логику в универсальном
  псевдокоде, который переносится в любой игровой движок и язык.
---

# `/archify` • Движок-независимая архитектура проекта

> [gamify](../gamify/SKILL.md) • Планирование: [planify](../planify/SKILL.md) • Далее (выбор стека и сборка): [prototypify](../prototypify/SKILL.md)

## Что читать на входе

- `specs/overview.md`, `specs/mechanics/*.md`, `specs/entities/*.md` (от `/specify`), `specs/fsm/*_fsm.md`, `specs/spec_coreloop.md`, `specs/balance_spec.md` (от `/planify`), `WORLD_BIBLE/setting.md` и `WORLD_BIBLE/README.md` (от `/worldify`).

## Запреты

1. Не привязывайся к конкретному движку, ЯП или API (никаких `MonoBehaviour`, `Node2D`, `Phaser.Scene`, `location.reload()`, `setInterval`).
2. Все сниппеты логики пиши только универсальным псевдокодом.
3. 1 объект/механика = 1 документ/модуль; в существующем проекте сначала запусти короткий Recon по [recon_and_rules.md](../gamify/references/recon_and_rules.md) и не меняй несвязанные файлы.

## Что фиксируется

1. **Тонкий `AGENTS.md`:** по образцу из [recon_and_rules.md](../gamify/references/recon_and_rules.md) — только проектные инварианты, указатель на целевые спеки и флаг `auto_testify: off`.
2. **Структура файлов:** `config/` (числа), `specs/` (`overview.md`, `mechanics/*.md`, `entities/*.md`, `fsm/*_fsm.md`, `spec_coreloop.md`, `balance_spec.md`, `module_contract.md`, `style_spec.md`, `bdd/*_bdd.md`, `tasks/*.md`), `WORLD_BIBLE/` (только нужные категории), `story/` (если есть сюжет/диалоги — в `.md` или формате движка), `src/` и `tests/` (после `/prototypify`), `GDD.md` (индекс на 4–6 экранов без дублирования текста).
3. **Слои в `specs/module_contract.md`:**
   - `InputAdapter` (опрос ввода и `input_buffer`, без физики и текста).
   - `<Entity>FSM` + `PhysicsWorld` (фиксированный/переданный `dt`, приоритет выходов до `OnUpdate`, чистый `reset_game()`):
     ```text
     MODULE CoreLoop:
       ENUM GameState = { MENU, PLAYING, PAUSED, GAME_OVER, VICTORY }
       FUNCTION tick(dt, input):
         IF current_state != PLAYING: RETURN
         IF simultaneous_death_and_win(): resolve_by_priority()
         step_all_fsms(dt, input)
         step_physics_and_collisions(dt)
       FUNCTION reset_game():
         clear_active_entities_and_projectiles()
         reset_timers_and_counters_from(config)
         set_all_fsms_to_initial_state()
         current_state = PLAYING
     ```
   - `ConfigStore` (все числа и пороги только из `config/`, на старте прототипа — временные значения).
   - `RenderView` + `AudioBus` (реагируют на состояния/события; замена примитивов Серого ящика на графику не меняет `FSM`).
   - `NarrativeBridge` *(только если есть `story/` — для `.md` или формата движка)*: синхронизация переменных по словарю DDD, проверка зарегистрированных тегов (`sfx`, `music`, `anim`, `cam`, `command`), блокировка/возврат ввода на границах сцены.

Проверь ссылки через [check_basis.py](../gamify/scripts/check_basis.py) и передай архитектуру в [/prototypify](../prototypify/SKILL.md).
