import sys

def get_user_agent(line):
    parts=line.split('"')

    if len(parts)>=2:
        return parts[-2]
    return None
if __name__=="__main__":
    if len(sys.argv) !=2:
        print("usage: enter filename and logfile ")
        sys.exit(1)
    filename=sys.argv[1]
    user_agent={}

    try:
        file=open(filename,"r")
        for line in file:
            ua=get_user_agent(line)
            if ua:
                if ua in user_agent:
                    user_agent[ua]+=1
                else:
                    user_agent[ua]=1
        file.close()
        print("total user_agent",len(user_agent))
        for ua in user_agent:
            print(ua,":",user_agent[ua])
    except Exception as e:
        print(e)



