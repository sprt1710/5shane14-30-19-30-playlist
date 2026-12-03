



list_ahang={}
def add(list_ahang:dict,category:str,singer:str,song:str)->dict:
    """_summary_

    Args:
        category (str): سبک
        song (str): آهنگ

    Returns:
        لیست موزیک
    """
    if category not in list_ahang:
        list_ahang[category]=[]
    if singer not in list_ahang[category]:list_ahang[category][singer]=[]
    
    else:
        res=list_ahang[category][singer].append(song)
        print(res)
        return