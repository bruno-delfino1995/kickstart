if [[ -f ~/.localrc ]]; then
  source ~/.localrc
fi

for cfg in ~/.config/zshrc.d/*; do
  source "$cfg"
done
