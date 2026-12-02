/**
 * main-roadmap.js
 * 対応: app/templates/main/roadmap.html
 * ロードマップ画面の処理（Vanilla JS）
 */
(function () {
    'use strict';

    var roadmapOfficeMap = null;
    var roadmapOfficeCenter = null;
    var roadmapMapInitRetryCount = 0;
    var ROADMAP_MAP_INIT_MAX_RETRY = 12;

    function readRoadmapMapRoot() {
        return document.getElementById('roadmap-office-map-area');
    }

    function isVisible(el) {
        return !!(el && (el.offsetWidth || el.offsetHeight || el.getClientRects().length));
    }

    async function loadGoogleMapsLibraries() {
        if (!window.google || !window.google.maps) return null;

        if (typeof window.google.maps.importLibrary === 'function') {
            var mapsLib = await window.google.maps.importLibrary('maps');
            var markerLib = await window.google.maps.importLibrary('marker');
            return {
                Map: mapsLib.Map,
                AdvancedMarkerElement: markerLib.AdvancedMarkerElement || null,
                Marker: window.google.maps.Marker || null,
                InfoWindow: window.google.maps.InfoWindow || null,
            };
        }

        return {
            Map: window.google.maps.Map || null,
            AdvancedMarkerElement: null,
            Marker: window.google.maps.Marker || null,
            InfoWindow: window.google.maps.InfoWindow || null,
        };
    }

    function showRoadmapMapFallback(message) {
        var mapRoot = readRoadmapMapRoot();
        if (!mapRoot) return;

        mapRoot.classList.add('is-fallback');
        mapRoot.textContent = message || '地図を表示できませんでした。';
        mapRoot.style.display = 'flex';
        mapRoot.style.alignItems = 'center';
        mapRoot.style.justifyContent = 'center';
        mapRoot.style.color = '#6e6e6e';
        mapRoot.style.fontSize = '12px';
        mapRoot.style.textAlign = 'center';
        mapRoot.style.padding = '0 12px';
        mapRoot.style.lineHeight = '1.4';
    }

    window.handleRoadmapMapError = function handleRoadmapMapError() {
        showRoadmapMapFallback('地図の読み込みに失敗しました。');
    };

    window.initRoadmapOfficeMap = async function initRoadmapOfficeMap() {
        var mapRoot = readRoadmapMapRoot();
        if (!mapRoot) return;
        if (!isVisible(mapRoot)) return;

        var hasApiKey = String(mapRoot.dataset.hasApiKey || '') === '1';
        if (!hasApiKey) {
            showRoadmapMapFallback('地図表示の設定が未完了です。');
            return;
        }

        if (!window.google || !window.google.maps) {
            if (roadmapMapInitRetryCount < ROADMAP_MAP_INIT_MAX_RETRY) {
                roadmapMapInitRetryCount += 1;
                window.setTimeout(function () {
                    window.initRoadmapOfficeMap();
                }, 250);
            }
            return;
        }

        var lat = Number(mapRoot.dataset.lat);
        var lng = Number(mapRoot.dataset.lng);
        if (!Number.isFinite(lat) || !Number.isFinite(lng)) {
            showRoadmapMapFallback('地図座標が不正です。');
            return;
        }

        var name = String(mapRoot.dataset.name || '提出先窓口');
        var address = String(mapRoot.dataset.address || '');
        var mapId = String(mapRoot.dataset.mapId || '').trim();
        var center = { lat: lat, lng: lng };
        roadmapOfficeCenter = center;

        if (mapRoot.dataset.mapInitialized === '1' && roadmapOfficeMap && window.google && window.google.maps) {
            if (window.google.maps.event && typeof window.google.maps.event.trigger === 'function') {
                window.google.maps.event.trigger(roadmapOfficeMap, 'resize');
            }
            if (roadmapOfficeCenter && typeof roadmapOfficeMap.setCenter === 'function') {
                roadmapOfficeMap.setCenter(roadmapOfficeCenter);
            }
            return;
        }

        try {
            var libs = await loadGoogleMapsLibraries();
            if (!libs || typeof libs.Map !== 'function') {
                showRoadmapMapFallback('地図ライブラリの読み込みに失敗しました。');
                return;
            }

            // 以前のフォールバック表示を消してから地図を生成する
            if (mapRoot.classList.contains('is-fallback')) {
                mapRoot.classList.remove('is-fallback');
                mapRoot.textContent = '';
                mapRoot.removeAttribute('style');
            }

            var mapOptions = {
                center: center,
                zoom: 16,
                mapTypeId: 'roadmap',
                disableDefaultUI: true,
                gestureHandling: 'cooperative',
            };
            if (mapId) {
                mapOptions.mapId = mapId;
            }

            roadmapOfficeMap = new libs.Map(mapRoot, mapOptions);
            console.info('[roadmap-map] generated', {
                elementId: 'roadmap-office-map-area',
                lat: center.lat,
                lng: center.lng,
            });

            mapRoot.dataset.mapInitialized = '1';
            mapRoot.classList.remove('is-fallback');
            roadmapMapInitRetryCount = 0;

            // mapId がある場合のみ AdvancedMarkerElement を利用する。
            var marker = null;
            var canUseAdvancedMarker = !!mapId && typeof libs.AdvancedMarkerElement === 'function';
            if (canUseAdvancedMarker) {
                marker = new libs.AdvancedMarkerElement({
                    position: center,
                    map: roadmapOfficeMap,
                    title: name,
                });
            } else if (typeof libs.Marker === 'function') {
                marker = new libs.Marker({
                    position: center,
                    map: roadmapOfficeMap,
                    title: name,
                });
            }

            if (!marker || typeof libs.InfoWindow !== 'function') return;

            var infoWindow = new libs.InfoWindow({
                content: '<div style="font-size:12px;line-height:1.4;"><strong>' +
                    name +
                    '</strong><br>' +
                    address +
                    '</div>',
            });

            if (typeof infoWindow.open === 'function') {
                infoWindow.open({ map: roadmapOfficeMap, anchor: marker });
            }

            if (canUseAdvancedMarker && typeof marker.addEventListener === 'function') {
                marker.addEventListener('gmp-click', function () {
                    if (typeof infoWindow.open === 'function') {
                        infoWindow.open({ map: roadmapOfficeMap, anchor: marker });
                    }
                });
            } else if (typeof marker.addListener === 'function') {
                marker.addListener('click', function () {
                    if (typeof infoWindow.open === 'function') {
                        infoWindow.open({ map: roadmapOfficeMap, anchor: marker });
                    }
                });
            }
        } catch (error) {
            console.error('Roadmap map initialization failed:', error);
            showRoadmapMapFallback('地図を表示できませんでした。');
        }
    };

    function initPdfPreviewModal() {
        var modal = document.getElementById('pdf-preview-modal');
        var modalImg = document.getElementById('pdf-preview-modal__img');
        if (!modal || !modalImg) return;

        document.addEventListener('click', function (e) {
            var previewImg = e.target.closest('.roadmap-card__document-image-area img');
            if (!previewImg) return;
            e.preventDefault();
            e.stopPropagation();
            var src = previewImg.getAttribute('src');
            if (!src) return;
            modalImg.setAttribute('src', src);
            modal.classList.add('is-open');
            modal.setAttribute('aria-hidden', 'false');
            document.body.style.overflow = 'hidden';
        });

        modal.addEventListener('click', function (e) {
            if (e.target.closest('.pdf-preview-modal__backdrop, .pdf-preview-modal__close')) {
                closeModal();
            }
        });

        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') {
                closeModal();
            }
        });

        function closeModal() {
            modal.classList.remove('is-open');
            modal.setAttribute('aria-hidden', 'true');
            document.body.style.overflow = '';
        }
    }

    function initRoadmapAccordion() {
        var cards = Array.prototype.slice.call(document.querySelectorAll('.roadmap-card[data-roadmap-card]'));
        if (cards.length === 0) return;

        function scheduleMapInitAttempts() {
            [120, 320, 620].forEach(function (delay) {
                window.setTimeout(function () {
                    if (typeof window.initRoadmapOfficeMap === 'function') {
                        window.initRoadmapOfficeMap();
                    }
                }, delay);
            });
        }

        function toggleCard(card) {
            var isExpanded = card.classList.contains('is-expanded');
            cards.forEach(function (c) {
                c.classList.remove('is-expanded');
            });
            if (!isExpanded) {
                card.classList.add('is-expanded');
            }
            scheduleMapInitAttempts();
        }

        cards.forEach(function (card) {
            var head = card.querySelector('.roadmap-card__head');
            if (head) {
                head.addEventListener('click', function (e) {
                    e.preventDefault();
                    toggleCard(card);
                });
            }

            card.addEventListener('click', function (e) {
                var target = e.target;
                if (
                    target.closest('.roadmap-card__head') ||
                    target.closest('.roadmap-card__action-button') ||
                    target.closest('.roadmap-card__document-image-area') ||
                    target.closest('.pdf-preview-modal')
                ) {
                    return;
                }
                e.preventDefault();
                toggleCard(card);
            });
        });

        var firstCard = cards[0];
        if (firstCard && !firstCard.classList.contains('is-expanded')) {
            firstCard.classList.add('is-expanded');
            scheduleMapInitAttempts();
        }
    }

    document.addEventListener('DOMContentLoaded', function () {
        initRoadmapAccordion();
        initPdfPreviewModal();
    });
})();

