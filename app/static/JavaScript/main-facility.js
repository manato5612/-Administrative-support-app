/**
 * main-facility.js
 * 対応: app/templates/main/facility.html
 * 施設ページの Google Map 初期化
 */
(function () {
    'use strict';
    let mapInitialized = false;

    function readMapElement() {
        return document.getElementById('facility-map-canvas');
    }

    function readMapRoot() {
        return document.getElementById('facility-map');
    }

    function readFallbackElement() {
        return document.getElementById('facility-map-fallback');
    }

    function readLatLng(el) {
        const lat = Number(el.dataset.lat);
        const lng = Number(el.dataset.lng);
        if (!Number.isFinite(lat) || !Number.isFinite(lng)) return null;
        return { lat: lat, lng: lng };
    }

    function readFacilityInfo(el) {
        return {
            name: (el?.dataset.name || '施設').trim(),
            address: (el?.dataset.address || '').trim(),
        };
    }

    function showFallback(message) {
        const fallback = readFallbackElement();
        if (!fallback) return;
        fallback.textContent = message;
        fallback.hidden = false;
    }

    function showMapAndHideFallback() {
        const fallback = readFallbackElement();
        if (fallback) fallback.hidden = true;
    }

    window.initFacilityMap = function initFacilityMap() {
        const mapEl = readMapElement();
        const mapRoot = readMapRoot();
        if (!mapEl || !window.google || !window.google.maps) return;

        const center = readLatLng(mapRoot || mapEl) || { lat: 34.6937377, lng: 135.5021651 };
        const info = readFacilityInfo(mapRoot);
        try {
            const map = new window.google.maps.Map(mapEl, {
                center: center,
                zoom: 15,
                mapTypeId: 'hybrid',
                disableDefaultUI: true,
                gestureHandling: 'greedy',
            });

            const marker = new window.google.maps.Marker({
                position: center,
                map: map,
                title: info.name,
            });

            const infoWindow = new window.google.maps.InfoWindow({
                content: '<div style="font-size:12px;line-height:1.4;"><strong>' +
                    info.name +
                    '</strong><br>' +
                    (info.address || '') +
                    '</div>',
            });
            infoWindow.open({ map: map, anchor: marker });
            marker.addListener('click', function () {
                infoWindow.open({ map: map, anchor: marker });
            });
            mapInitialized = true;
            showMapAndHideFallback();
        } catch (error) {
            showFallback('Google Map の初期化に失敗しました。APIキー設定を確認してください。');
        }
    };

    window.handleFacilityMapError = function handleFacilityMapError() {
        showFallback('Google Maps API の読み込みに失敗しました。APIキーやリファラ制限を確認してください。');
    };

    document.addEventListener('DOMContentLoaded', function () {
        const mapRoot = readMapRoot();
        if (!mapRoot) return;

        const hasApiKey = mapRoot.dataset.hasApiKey === '1';
        if (!hasApiKey) {
            showFallback('Google Maps APIキー未設定のため地図を表示できません。');
            return;
        }

        // APIが読み込めないケースを画面上で判別できるようにする
        window.setTimeout(function () {
            if (!mapInitialized) {
                showFallback('地図を表示できません。Google Maps APIキーや課金設定を確認してください。');
            }
        }, 4000);
    });
})();
