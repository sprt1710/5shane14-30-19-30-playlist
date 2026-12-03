



from show import *
from add import *
from delete import *
while True:
    print ("AVA playlist")
    
    playlist={"ghadimi":{"hydeh&mahasti":["masti","donya","soghati","dele divoone","shabe eshgh","sahar dokhtare nazam","azizam"],"ebi&dariush":["shame mahtab","ghorbat","shaghayegh","setarehaye sorbi","noono paniro sabzi"],"aref&amoo hasan":["ki behtaraz to","rotab","soltane ghalbha","ye dokhtar daram"],"googoosh":["mordab","divare sangi","gharibe ashena","bavar kon","ejaz"]}},{"jadid":{"shadmehr":["sabab","daste man nist","adam foroosh","setare","mahal","fahghat ba to"],"reza sadeghi":["baroon","faramooshet mikardam","naro","hameye oon rozaie ke gozasht","vaysa donya"],"sogand":["kash mishod","noono namak","modele man","baroon","tehran"],"chavoshi":["zakhmi","afsar","khianat","saat divari"]}},{"remix":["dj fere98","dj moien54","abo atash100","jade chaloos"]}
    
    while True:
        meno_playlist=input("1.show playlist 2.add song 3.delete song 4.exit: ")
        match meno_playlist:
            case "1":
                show(playlist)
            case "2":
                add_category=input("che sabkie?:ghadimi,jadid,remix: ")
                add_singer=input("khanande kist?:")
                add_song=input("esme ahang:")
                add(add_category,add_singer,add_song)
            case "3":
                hazf_category=input("kodom hazf she?: ")
                hazf_singer=input("kodom?: ")
                hazf_song=input("kodoom?: ")
                delete(playlist,hazf_category,hazf_singer,hazf_song)
            case "4":
                print("good bye")
                break
            case   _:
                print("error")


                
        
                                

                        





                


        
        

        
        




