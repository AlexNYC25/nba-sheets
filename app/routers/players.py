from fastapi import APIRouter, HTTPException
from typing import List

from app.schemas.player import Player, PlayerCreate, PlayerUpdate

router = APIRouter(prefix="/players", tags=["players"])

# In-memory store used as a placeholder until a database is wired up
_players: dict[int, dict] = {}
_next_id: int = 1


def reset_store() -> None:
    """Reset the in-memory store. Intended for use in tests."""
    global _next_id
    _players.clear()
    _next_id = 1


@router.get("/", response_model=List[Player])
def list_players():
    return [Player(id=pid, **data) for pid, data in _players.items()]


@router.get("/{player_id}", response_model=Player)
def get_player(player_id: int):
    if player_id not in _players:
        raise HTTPException(status_code=404, detail="Player not found")
    return Player(id=player_id, **_players[player_id])


@router.post("/", response_model=Player, status_code=201)
def create_player(player: PlayerCreate):
    global _next_id
    player_id = _next_id
    _players[player_id] = player.model_dump()
    _next_id += 1
    return Player(id=player_id, **_players[player_id])


@router.put("/{player_id}", response_model=Player)
def update_player(player_id: int, player: PlayerUpdate):
    if player_id not in _players:
        raise HTTPException(status_code=404, detail="Player not found")
    stored = _players[player_id]
    updates = player.model_dump(exclude_unset=True)
    stored.update(updates)
    _players[player_id] = stored
    return Player(id=player_id, **stored)


@router.delete("/{player_id}", status_code=204)
def delete_player(player_id: int):
    if player_id not in _players:
        raise HTTPException(status_code=404, detail="Player not found")
    del _players[player_id]
