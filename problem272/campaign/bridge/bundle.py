from replay import *
def write(name,obj):
    with open(name,'wb') as raw:
        raw.write(gzip.compress(json.dumps(obj,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':
    data=[part for name in sys.argv[2:] for part in read(name)]
    write(sys.argv[1],data)
    main(sys.argv[1])
