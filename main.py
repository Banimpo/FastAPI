from fastapi import FastAPI, Path, HTTPException
from dataclasses import dataclass, asdict
from typing import Union
import json

#===== Structure de données : Dictionnaire indexé par pokemon id =====#
with open("pokemons.json", "r", encoding="utf-8-sig") as f:
    pokemons_list = json.load(f)

list_pokemons = {k+1:v for k, v in enumerate(pokemons_list)}
#======================================================================
@dataclass
class Pokemon() :
    id: int
    name: str
    types: list[str]
    total: int
    hp: int
    attack: int
    defense: int
    attack_special: int
    defense_special: int
    speed: int
    evolution_id: Union[int, None] = None
#======================================================================

app = FastAPI()

@app.get("/total_pokemons")
def get_total_pokemons() -> dict:
    return {"total":len(list_pokemons)}

@app.get("/pokemons")
def get_all_pokemons() -> list[Pokemon]:
    res = []
    for id in list_pokemons:
        res.append(Pokemon(**list_pokemons[id]))
    return res

@app.get("/pokemon/{id}")
def get_pokemon_by_id(id: int = Path(ge=1)) -> Pokemon:
    if id not in list_pokemons :
        raise HTTPException(status_code=404, detail="ce pokemon n'existe pas")
    return Pokemon(**list_pokemons[id])



@app.post("/pokemon/")
def create_pokemon(pokemon:Pokemon) -> Pokemon :
    if pokemon.id in list_pokemons :
        raise HTTPException(status_code=404, detail =f"le pojemon {pokemon.id} existe deja")
    
    list_pokemons[pokemon.id] = asdict(pokemon)

    return pokemon 



@app.put("/pokemon/{id}")
def update_pokemon(pokemon: Pokemon, id: int = Path(ge = 1)) -> Pokemon :
    if pokemon.id in list_pokemons :
        raise HTTPException(status_code=404, detail =f"le pojemon {pokemon.id} existe deja")

    list_pokemons[id] = asdict(pokemon)
    return pokemon 



@app.delete("/pokemon/{id}")
def delete_pokemon(id: int = Path(ge=1)) -> Pokemon :
    if id in list_pokemons:
        pokemon = Pokemon(**list_pokemons[id])
        del list_pokemons[id]
        return pokemon
    raise HTTPException(status_code=404, detail =f"le pojemon {pokemon.id} existe deja")



@app.get("/types/")
def get_all_types() -> list[str]:
    types = []
    for pokemon in pokemons_list :
        for type in pokemon["types"]:
            if type not in types :
                types.append(type)
    types.sort()
    return  types



