import requests
from openai import OpenAI
from pydantic import BaseModel



#feed prompt to agent
#receive data from agent
#call API
#map data to response

def GiveMeBusiness(prompt):


    llm = OpenAI(api_key=MUJ_APIKEY)

    class NenintoParams(BaseModel):
        city: str
        area: str
        value_from: int
        value_to: int

    system_message =(
        "Extract exactly theese four fields from the user's message and return ONLY JSON"
        "city: city name (string)\n"
        "area: business area/category (string)\n"
        "value_from: (integer)\n"
        "value_to: (integer)\n"
        )

    response = llm.responses.parse(
        model = "gpt-4o-2024-08-06",
        input=[
        {
            "role": "system",
            "content": system_message,
        },
        {"role": "user", "content": prompt},
    ],
    text_format=NenintoParams,
    )

    return neninto_api(params=response)


 # api call do portálu veřejných zakázek CZ
def neninto_api(params):


    url = "api-url"

    try:
        response = requests.get(url, params)
        data = response.json()

        return {
            "city": params.city,
            "area": params.area,
            "value_from": params.value_from,
            "value_to": params.value_to,
            "limit": 10,
            "contracts": data.get("contracts")        
        }
    
    except Exception as error:
        print(error)


# call funkce a print výsledku
result = GiveMeBusiness("nějaký prompt/message od usera.....")
contracts = result.get("contracts")
for contract in contracts:
    popis = contract.get("popis")
    vystaveni = contract.get("vystaveni_zakazky")
    rozsah_ceny = contract.get("rozsah_ceny")

    print(f"Popis: {popis}")
    print(f"Vystavení zakázky: {vystaveni}")
    print(f"Rozsah ceny: {rozsah_ceny}")


            



