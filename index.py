
import requests
import time

ids = open("ids.txt", "r").read().splitlines()

print(len(ids))
ids = list(set(ids)) # remove duplicates
print(len(ids))

for id in ids:
    y = 0
    x = 0
    while x < 30 and y < 3:
        filename = ""
        if y == 2:
            filename = f"images/thriplash/{id}_{x}_{y}.png"
        else:
            filename = f"images/normal/{id}_{x}_{y}.png"
        url = f"https://s3.amazonaws.com/jbg-blobcast-artifacts/quiplash3Game/{id}/image-{x}-{y}.png"

        while True:
            try:
                req = requests.get(url)
                break
            except:
                time.sleep(15)

        print(req.status_code)
        
        if req.status_code == 200:
            print(f"downloaded on {id} {x} {y}")
            with open(filename, "wb") as f:
                f.write(req.content)
            x += 1
        elif req.status_code != 403:
            print(f"huh???? {req.status_code}")
        else:
            print(f"no download on {id} {x} {y}")
            time.sleep(1)
            y += 1 #disgusting but w/e
                    