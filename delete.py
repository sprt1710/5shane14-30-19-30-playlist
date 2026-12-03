



list_ahang={}
def delete(list_ahang:dict,category:str,singer:str,song:str)->dict:
    if category in list_ahang:
        if singer in list_ahang[category]:
            if song in list_ahang[category][singer]:
                list_ahang[category][singer].remove(song)
    return