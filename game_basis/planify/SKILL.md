---
name: planify
description: >-
  Готовит контракты под разработку до выбора движка: таблицы FSM на псевдокоде,
  проверки Дано-Когда-Тогда, расчёт баланса, постановку задач и граф сцен.
---

# `/planify` • Контракты, баланс и постановка задач (без стека)

> [gamify](../gamify/SKILL.md) • Вход: [sdd-verify](../sdd-verify/SKILL.md), [world-verify](../world-verify/SKILL.md) • Архитектура: [archify](../archify/SKILL.md) • Далее: [prototypify](../prototypify/SKILL.md)

## Что читать на входе

- Из `/specify` и `/sdd-verify`: `specs/overview.md`, `specs/mechanics/*.md`, `specs/entities/*.md`.
- Из `/worldify` и `/world-verify`: `WORLD_BIBLE/setting.md`, а при наличии сцен — `WORLD_BIBLE/scenes/*.md` и `WORLD_BIBLE/scenes/*_draft.md`.

## Запреты и Fallback

1. Не зашивать API движка и ЯП (движок выбирается позже в [/prototypify](../prototypify/SKILL.md)).
2. 1 механика / 1 сущность / 1 сцена / 1 задача = 1 документ; не создавай разделы и проверки «для полноты».
3. **Fallback:** если верификация не пройдена — проверь пробелы и при противоречиях остановись, предложив `/sdd-verify` / `/world-verify`. Если не заданы TTK или приоритет одновременных событий — уточняй их **по 1 вопросу за шаг** на простом языке от ответа пользователя (технические термины — только в скобках) и после ответа сам обнови спеки.

## Что оформляется

1. **Пофайловые FSM (`specs/fsm/<id>_fsm.md`):**
   - Таблица переходов (приоритет выходов сверху вниз → затем `OnUpdate`), закрытая матрица конфликтов и логика на универсальном псевдокоде:
     ```text
     FUNCTION step_fsm(state, input, dt, cfg):
       IF hazard_hit: RETURN transition_to(StDead)
       IF state == StNormal AND input.dash AND charges > 0:
         charges -= 1; timer = cfg.dash_duration
         RETURN transition_to(StDash)
       UPDATE_STATE(state, input, dt, cfg)
     ```
2. **`specs/spec_coreloop.md`:** `MENU → PLAYING → PAUSED → GAME_OVER / VICTORY`, приоритет одновременных событий и правила чистого `reset_game()`.
3. **Пофайловые BDD (`specs/bdd/<scope>_bdd.md`):** сценарии `Дано — Когда — Тогда` на переходы, стыки, неуязвимость, 5 рестартов подряд и (если есть) пороги/события сцен.
4. **Баланс (`specs/balance_spec.md`):** волновой темп Канала потока (4 такта), броня с убывающей отдачей, EHP/TTK, экономика `Sources / Sinks / Converters`, детерминированный PRNG (при критичном рандоме) и ТЗ на симуляцию 1000 прогонов (~80% в рядовом, 45–55% в тяжёлом бою).
5. **Граф сцен** *(если есть сюжет/диалоги)*: проверка 2+ путей до выхода без тупиков и софт-локов на разовых выборах; логическая разметка узлов под хранение в `.md` или перенос в формат выбранного движка в `/prototypify`.
6. **Постановка задач (`specs/tasks/<task_id>.md`):** прочитай [task.md](./templates/task.md) и оформи задачи (начиная с прототипа ключевых механик и далее по этапам).

После фиксации передай материалы в [/archify](../archify/SKILL.md) (или в [/prototypify](../prototypify/SKILL.md), если архитектура уже закреплена).
