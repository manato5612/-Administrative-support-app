/**
 * account-new-account-registration-confirmation.js
 * 対応: app/templates/account/new-account-registration-confirmation.html
 */
(function ($) {
    'use strict';

    $(function () {
        initNavigation();
        initActions();
        initFileRegistration();
        initEditablePersonalInfoRows();
        initPostalCodeLookup();
        initSubmitButtonState();
        renderRegisteredDocuments();
    });

    function initNavigation() {
        var $backBtn = $('#rc-back-btn');
        var $closeBtn = $('#rc-close-btn');

        if ($backBtn.length > 0) {
            $backBtn.on('click', function () {
                window.history.back();
            });
        }
        if ($closeBtn.length > 0) {
            $closeBtn.on('click', function () {
                window.location.href = '/opening';
            });
        }
    }

    function initActions() {
        $('.narc-uploaded-card__cancel').on('click', function () {
            var targetInputId = $(this).data('targetInput');
            if (!targetInputId) return;
            clearRegisteredDocument(targetInputId);
            renderRegisteredDocuments();
        });
    }

    function initFileRegistration() {
        var $frontInput = $('#narc-front-file');
        var $backInput = $('#narc-back-file');
        if ($frontInput.length === 0 && $backInput.length === 0) return;

        if ($frontInput.length > 0) {
            $frontInput.on('change', function () {
                persistSelectedImage($frontInput, 'idVerification.frontImage');
            });
        }
        if ($backInput.length > 0) {
            $backInput.on('change', function () {
                persistSelectedImage($backInput, 'idVerification.backImage');
            });
        }
    }

    function initEditablePersonalInfoRows() {
        var $rows = $('.narc-form-group-item');
        if ($rows.length === 0) return;

        function syncRowClass($row) {
            var $input = $row.find('input, select').first();
            if ($input.length === 0) return;
            $row.toggleClass('is-filled', $.trim($input.val() || '') !== '');
        }

        $rows.each(function () {
            var $row = $(this);
            var $input = $row.find('input, select').first();
            if ($input.length === 0) return;
            $input.on('focus', function () {
                $row.addClass('is-filled');
            });
            $input.on('blur input change', function () {
                syncRowClass($row);
            });
            syncRowClass($row);
        });
    }

    function initPostalCodeLookup() {
        var $postalInput = $('#postal-code');
        var $prefectureInput = $('#prefecture');
        var $addressInput = $('#address-line');
        var $searchBtn = $('#narc-postal-search-btn');
        var $searchContainer = $('.narc-postal-search-container');

        if ($postalInput.length === 0 || $prefectureInput.length === 0 || $addressInput.length === 0 || $searchBtn.length === 0) return;

        function normalizeZipCode(value) {
            return String(value || '').replace(/\D/g, '');
        }

        function applyAddress(result) {
            var prefectureName = result.address1 || '';
            var city = result.address2 || '';
            var town = result.address3 || '';
            $prefectureInput.val(prefectureName);
            $addressInput.val($.grep([city, town], function (part) {
                return part && $.trim(part) !== '';
            }).join(''));
            $prefectureInput.trigger('input');
            $addressInput.trigger('input');
        }

        function lookup() {
            var zipCode = normalizeZipCode($postalInput.val());
            if (zipCode.length !== 7) return;

            $.ajax({
                url: 'https://zipcloud.ibsnet.co.jp/api/search',
                method: 'GET',
                dataType: 'json',
                data: { zipcode: zipCode },
            }).done(function (payload) {
                if (!payload || !$.isArray(payload.results) || payload.results.length === 0) return;
                applyAddress(payload.results[0]);
            }).fail(function (error) {
                console.error('Postal code lookup failed:', error);
            });
        }

        function syncSearchButtonState() {
            var zipCode = normalizeZipCode($postalInput.val());
            var isEnabled = zipCode.length === 7;
            $searchBtn.prop('disabled', !isEnabled).toggleClass('is-enabled', isEnabled);
            if ($searchContainer.length > 0) {
                $searchContainer.toggleClass('is-enabled', isEnabled);
            }
        }

        $postalInput.on('input', syncSearchButtonState);
        $searchBtn.on('click', function () {
            if ($searchBtn.prop('disabled')) return;
            lookup();
        });
        syncSearchButtonState();
    }

    function initSubmitButtonState() {
        var $submitBtn = $('#narc-submit-btn');
        if ($submitBtn.length === 0) return;

        var requiredIds = [
            'last-name',
            'first-name',
            'last-name-kana',
            'first-name-kana',
            'phone-number',
            'birth-date',
            'gender',
            'postal-code',
            'prefecture',
            'address-line',
        ];

        $.each(requiredIds, function (_, id) {
            var $input = $('#' + id);
            if ($input.length === 0) return;
            $input.on('input change blur', syncSubmitButtonState);
        });

        $('input[name="doc_type"]').on('change', syncSubmitButtonState);
        syncSubmitButtonState();
    }

    function syncSubmitButtonState() {
        var $submitBtn = $('#narc-submit-btn');
        if ($submitBtn.length === 0) return;

        var requiredIds = [
            'last-name',
            'first-name',
            'last-name-kana',
            'first-name-kana',
            'phone-number',
            'birth-date',
            'gender',
            'postal-code',
            'prefecture',
            'address-line',
        ];

        var allFieldsFilled = true;
        $.each(requiredIds, function (_, id) {
            var $input = $('#' + id);
            if ($input.length === 0 || $.trim($input.val() || '') === '') {
                allFieldsFilled = false;
                return false;
            }
            return true;
        });

        var $selectedDocType = $('input[name="doc_type"]:checked').first();
        var requiresBackImage = !!($selectedDocType.length > 0 && $selectedDocType.data('backSrc'));
        var hasFrontImage = !!safeGetItem('idVerification.frontImage');
        var hasBackImage = !!safeGetItem('idVerification.backImage');
        var docsReady = hasFrontImage && (!requiresBackImage || hasBackImage);

        var enabled = allFieldsFilled && docsReady;
        $submitBtn.prop('disabled', !enabled).toggleClass('is-enabled', enabled);
    }

    function renderRegisteredDocuments() {
        var $docTypeInput = $('input[name="doc_type"]:checked').first();
        var requiresBackImage = !!($docTypeInput.length > 0 && $docTypeInput.data('backSrc'));

        var frontStorage = safeGetItem('idVerification.frontImage');
        var backStorage = safeGetItem('idVerification.backImage');

        var $frontUploadCard = $('#narc-front-sample-image').closest('.narc-upload-card');
        var $backUploadCard = $('#narc-back-sample-image').closest('.narc-upload-card');
        var $frontUploadedCard = $('#narc-front-uploaded-card');
        var $backUploadedCard = $('#narc-back-uploaded-card');
        var $frontUploadedImage = $('#narc-front-uploaded-image');
        var $backUploadedImage = $('#narc-back-uploaded-image');

        if ($frontUploadCard.length > 0 && $frontUploadedCard.length > 0 && $frontUploadedImage.length > 0) {
            var hasFront = !!frontStorage;
            $frontUploadCard.prop('hidden', hasFront);
            $frontUploadedCard.prop('hidden', !hasFront);
            if (hasFront) {
                $frontUploadedImage.attr('src', frontStorage);
            } else {
                $frontUploadedImage.removeAttr('src');
            }
        }

        if ($backUploadCard.length > 0 && $backUploadedCard.length > 0 && $backUploadedImage.length > 0) {
            if (!requiresBackImage) {
                $backUploadCard.prop('hidden', true);
                $backUploadedCard.prop('hidden', true);
                $backUploadedImage.removeAttr('src');
                syncSubmitButtonState();
                return;
            }
            var hasBack = !!backStorage;
            $backUploadCard.prop('hidden', hasBack);
            $backUploadedCard.prop('hidden', !hasBack);
            if (hasBack) {
                $backUploadedImage.attr('src', backStorage);
            } else {
                $backUploadedImage.removeAttr('src');
            }
        }

        syncSubmitButtonState();
    }

    function clearRegisteredDocument(targetInputId) {
        if (targetInputId === 'narc-front-file') {
            safeRemoveItem('idVerification.frontImage');
        } else if (targetInputId === 'narc-back-file') {
            safeRemoveItem('idVerification.backImage');
        }
    }

    function persistSelectedImage($fileInput, storageKey) {
        var fileEl = $fileInput.get(0);
        if (!(fileEl && fileEl.files && fileEl.files.length > 0)) {
            safeRemoveItem(storageKey);
            renderRegisteredDocuments();
            return;
        }

        var reader = new FileReader();
        reader.onload = function (event) {
            if (event && event.target && event.target.result) {
                safeSetItem(storageKey, event.target.result);
                renderRegisteredDocuments();
            }
        };
        reader.readAsDataURL(fileEl.files[0]);
    }

    function safeGetItem(key) {
        try {
            return window.sessionStorage.getItem(key);
        } catch (error) {
            console.error('Failed to access sessionStorage:', error);
            return null;
        }
    }

    function safeRemoveItem(key) {
        try {
            window.sessionStorage.removeItem(key);
        } catch (error) {
            console.error('Failed to access sessionStorage:', error);
        }
    }

    function safeSetItem(key, value) {
        try {
            window.sessionStorage.setItem(key, value);
        } catch (error) {
            console.error('Failed to access sessionStorage:', error);
        }
    }
})(jQuery);
