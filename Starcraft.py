import json

data = {
  "network": "RU Craft",
  "servers": [
    {
      "id": "survival",
      "name": "Выживание",
      "max_players": 100,
      "region": "Москва",
      "created_at": "2022-05-01"
    },
    {
      "id": "creative",
      "name": "Творчество",
      "max_players": 50,
      "region": "Санкт-Петербург",
      "created_at": "2023-01-15"
    },
    {
      "id": "anarchy",
      "name": "Анархия",
      "max_players": 200,
      "region": "Новосибирск",
      "created_at": "2021-09-10"
    }
  ]
}
with open("servers.json", "w", encoding="utf-8")as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

player = {
  "generated_at": "2026-12-17",
  "players": [
    {
      "id": 1,
      "name": "Иван Петров",
      "nick": "ivan_petrov",
      "email": "ivan.petrov@mail.ru",
      "password": "x7Kp2mQ9",
      "registered_at": "2024-03-15",
      "last_login": "2026-12-10",
      "server": "survival",
      "status": "gold",
      "city": "Москва"
    }
  ]
}

with open("players.json", "w", encoding="utf-8") as f:
  json.dump(player, f, ensure_ascii=False, indent=2)