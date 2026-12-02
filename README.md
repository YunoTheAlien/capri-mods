# Capri mods

Mods for this build of Capri, the desktop companion. Find one you like, or send in your own.

Every mod here is checked before it's listed, so these are the ones known to work with this build. Capri's Browse
mods shows them first. Lachy's capri-mods directory is listed after them, marked as his, since his may not work with
this build.

## Kinds of mod

1. **Settings mods and drop-in packs** (`.capri-mod`): names, colours, her lines and numbers taken over or added to.
2. **Code mods** (`.capri-code`): C# that Capri compiles and runs. Capri always asks before running one, and one that
   reaches for more (starting programs, reading the keyboard, saved secrets) shows its warnings in its cog panel too.
3. **Skins** (`.capri-skin`): a zip of pictures that replace or add to her art.
4. **Skills** (`.capri-skill`): know-how for a game, which she follows when she plays it.

A mod adds to Capri, laying new info or items over what she has (names, colours, skins, intros, screensavers). A
plug-in is a whole module that could be used on its own, with its own window (Email, Neoni, Tamagotchi): a code mod
marked `// kind: app`, listed under Plug-ins and off until you turn it on. Her own global helpers, like planning, ship
with her as files and are never mods.

How to make each is in MODDING.md, in Capri under Mainframe > Mods > Make a mod.

## Sending in a mod

1. Fork this repository.
2. Add a folder under `mods/` named after your mod, holding the mod file and a short `README.md` saying what it does.
3. Add a picture called `preview.png`, about 16:9, if you have one. It's what people see in Browse mods.
4. Open a pull request. It's checked by hand before it's merged, and merging lists it.

## For whoever merges

Before each push, from this folder's top:

```
python -I tools/make-index.py
python -I tools/make-tree.py
```

`index.json` gives Browse mods each mod's name, author and description; `tree.json` is the list she reads, with each
file's git hash, so she checks every download against it.

## Licences

Each mod keeps its author's own licence; say yours in your mod's README. The tools in `tools/` are free to use.
