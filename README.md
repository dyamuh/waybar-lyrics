# waybar-lyrics

Add synced live lyrics onto your Waybar with this custom module using a Python script that interacts with the open source Lyrica API to pull live lyrics and display them anywhere onto your Waybar. No unknown packages that require building, just one simple Python script.

## Usage

To use this module, open your current waybar's config file and add the contents of the repository's config file into there somewhere then add "custom/lyrics" to modules-left, modules-right or modules-center. Next, place the lyrics.py file into the same folder as the config file. Lastly, do any styling to make it blend right into your waybar by targeting it in the CSS file with #custom-lyrics.

## Troubleshooting
Make sure playerctl and python3 is installed on your machine for this custom module to work. If it's still not working, please open up an issue and wait patiently. Thanks!

## Posting Dotfiles 

If you are interested in publicizing your dotfiles anywhere on the internet while using this custom module, please give credits back to the repository in the README.md file. It is much appreciated. 
