if [[ -z $1 || -z $2 ]]; then echo "arguments are missing"; exit; fi
ls "$1" | while read -r file; do
    gwenview "$1/$file"
    gwenview "$2/$file"
    echo "[A]pprove/[R]eject?"
    read -r ans </dev/tty
    if [[ "$ans" == "R" ]]; then
        echo "$file" >> bad.txt
    fi
done
