if [[ -z $1 || -z $2 ]]; then echo "source/dest arguments are missing"; exit; fi

cat bad.txt | while read -r file; do
    rm "$2/$file"
    cp "$1/$file" "$2/$file"
    gwenview "$2/$file"
done
