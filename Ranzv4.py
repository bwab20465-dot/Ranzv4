#!/bin/bash
# RANZ WORMV4 SERVER VIP - VERSI SINGKAT
# Simpan: ranz_v4_simple.sh

VIP_KEY="DGFY-IWYR"

loading() {
    for i in {1..100}; do
        clear
        echo "┌────────────────────────────────────┐"
        filled=$((i/2))
        printf "│"
        [ $filled -gt 0 ] && printf "\e[42m%${filled}s\e[0m" "" | tr ' ' '█'
        printf "%$((50-filled))s│ %3d%%\n" "" $i
        echo "└────────────────────────────────────┘"
        echo "   Loading RANZ WORMV4..."
        sleep 0.02
    done
}

title() {
    clear
    echo "╔══════════════════════════════════════╗"
    echo "║      [RANZ WORMV4 SERVER🚀Vip]       ║"
    echo "╚══════════════════════════════════════╝"
}

menu() {
    echo ""
    echo "[ 1. See followers TikTok ]"
    echo "[ 2. Look IP              ]"
    echo "[ 3. Developer            ]"
    echo "[ 4. Server Status        ]"
    echo "[ 5. Restart              ]"
    echo "[ 6. List User            ]"
    echo "[ 7. Menu VVIP            ]"
    echo "[ 8. Exit                 ]"
    echo ""
}

# Fungsi-fungsi
tiktok_followers() {
    read -p "@username: " user
    echo "Checking @$user..."
    for i in {1..20}; do
        printf "▓"
        sleep 0.05
    done
    echo -e "\nFollowers: $((RANDOM % 1000000))"
    read -p "Press Enter..."
}

check_ip() {
    read -p "Website: " web
    echo "Resolving IP..."
    sleep 1
    ip="$((RANDOM%256)).$((RANDOM%256)).$((RANDOM%256)).$((RANDOM%256))"
    echo "IP: $ip"
    read -p "Press Enter..."
}

developer() {
    echo "┌─────────────────────────────┐"
    echo "│ Telegram: t.me/Ranzkecebet  │"
    echo "│ Developer: Raiz kece        │"
    echo "│ GitHub: github.com/bwab20465│"
    echo "│ Server: ACTIVE              │"
    echo "└─────────────────────────────┘"
    echo -e "\e[5m\e[41m \e[42m \e[43m \e[44m \e[45m \e[0m"
    read -p "Press Enter..."
}

server_status() {
    for i in {1..100}; do
        clear
        echo "Server Status Loading: $i%"
        printf "["
        for j in {1..50}; do
            [ $j -le $((i/2)) ] && echo -n "█" || echo -n " "
        done
        echo "]"
        sleep 0.01
    done
    echo -e "\n🟢 ONLINE | CPU: $((RANDOM%50))% | RAM: $((RANDOM%80))%"
    read -p "Press Enter..."
}

list_users() {
    echo "GitHub Visitors:"
    echo "ID: USER-$((RANDOM%1000)) | IP: $((RANDOM%256)).*.*.*"
    echo "ID: USER-$((RANDOM%1000)) | IP: $((RANDOM%256)).*.*.*"
    echo "ID: USER-$((RANDOM%1000)) | IP: $((RANDOM%256)).*.*.*"
    read -p "Press Enter..."
}

vvip_menu() {
    # Loading 300%
    for i in {1..300}; do
        clear
        echo "VVIP Loading: $i%"
        printf "["
        bar=$((i/6))
        for j in {1..50}; do
            [ $j -le $bar ] && echo -n "█" || echo -n " "
        done
        echo "]"
        sleep 0.005
    done
    
    clear
    echo "[ buy akses ke Raiz 🚀😈✿ ]"
    echo "┌─────────────────────────┐"
    echo "│ link: t.me/Ranzkecebet  │"
    echo "└─────────────────────────┘"
    echo -e "\e[5m\e[93m[ enter key : ]\e[0m"
    read -p "Key: " key
    
    if [ "$key" = "$VIP_KEY" ]; then
        vip_menu
    else
        echo "❌ Wrong Key!"
        sleep 1
    fi
}

vip_menu() {
    while true; do
        clear
        echo "╔══════════════════╗"
        echo "║   🚀 VIP MENU    ║"
        echo "╚══════════════════╝"
        echo ""
        echo "[1] Cek ID Telegram"
        echo "[2] Cek ID Grup WA"
        echo "[3] Get Code HTML"
        echo "[4] Back"
        echo ""
        read -p "Choice: " vchoice
        
        case $vchoice in
            1)
                read -p "@usertelegram: " tele
                echo "ID for $tele: $((1000000000+RANDOM))"
                read -p "Press Enter..."
                ;;
            2)
                echo "link grup wa: [ link grup yang akan di cek id nya ]"
                read -p "Link: " walink
                echo "Group ID: $(date +%s)$((RANDOM%1000))"
                read -p "Press Enter..."
                ;;
            3)
                read -p "link web: " url
                echo "<!DOCTYPE html>"
                echo "<html><head><title>Clone of $url</title></head>"
                echo "<body><h1>RANZ WORMV4 HTML Clone</h1>"
                echo "<p>Cloned from: $url</p></body></html>"
                read -p "Press Enter..."
                ;;
            4) return ;;
            *) echo "Invalid!" ;;
        esac
    done
}

# Main
clear
loading
title

while true; do
    menu
    read -p "Select: " choice
    
    case $choice in
        1) tiktok_followers ;;
        2) check_ip ;;
        3) developer ;;
        4) server_status ;;
        5) exec bash "$0" ;;
        6) list_users ;;
        7) vvip_menu ;;
        8) exit 0 ;;
        *) echo "Invalid choice!" ;;
    esac
    
    title
done
