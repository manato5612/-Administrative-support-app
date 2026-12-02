/**
 * main-question.js
 * 対応: app/templates/main/question.html
 *
 * DB から渡された window.QUESTIONS_DATA を使って質問を動的レンダリング。
 * 質問タイプ: choice（選択肢ボタン）/ text・date・number（入力フィールド）
 * 選択肢の override_next_question_id / 質問の next_question_id で分岐対応。
 */
(function ($) {
    'use strict';

    // Flask から注入された DB 質問データ（空の場合は [] ）
    var questions = (window.QUESTIONS_DATA && window.QUESTIONS_DATA.length > 0)
        ? window.QUESTIONS_DATA
        : [];

    // id → question のマップ
    var questionsById = {};
    $.each(questions, function (_, q) {
        questionsById[q.id] = q;
    });

    // 現在表示中の質問 ID・表示番号・戻り用スタック
    var currentQuestionId = questions.length > 0 ? questions[0].id : null;
    var questionNumber = 1;
    var questionHistory = []; // { id, number } のスタック
    var selectedAnswers = {};

    $(function () {
        initCancelButton();

        if (questions.length === 0) {
            showNoQuestionsMessage();
            return;
        }

        initAnswerArea();
        initNextButton();
        renderQuestion();
    });

    // ── キャンセルボタン ─────────────────────────
    function initCancelButton() {
        var $cancelBtn = $('#close-btn-navi');
        if ($cancelBtn.length > 0) {
            $cancelBtn.on('click', function () {
                window.history.back();
            });
        }
    }

    // ── 質問なし時のメッセージ ───────────────────
    function showNoQuestionsMessage() {
        var $card = $('.question-card');
        if ($card.length === 0) return;
        $card.html('<p class="question-card__hint" style="text-align:center; padding:2rem 0;">この項目の質問は現在準備中です。</p>');
    }

    // ── 回答エリアのイベント（委任） ─────────────
    function initAnswerArea() {
        var $answerArea = $('.question-card__answer-options');
        if ($answerArea.length === 0) return;

        // choice: ボタン選択トグル
        $answerArea.on('click', '[data-answer]', function () {
            var $target = $(this);
            var currentQuestion = questionsById[currentQuestionId];
            var isAlreadySelected = $target.hasClass('is-selected');

            if (isAlreadySelected) {
                $target.removeClass('is-selected');
                if (currentQuestion) delete selectedAnswers[currentQuestion.id];
                updateNextButtonState();
                updateHint(false);
                return;
            }

            $answerArea.find('[data-answer]').removeClass('is-selected');
            $target.addClass('is-selected');
            selectedAnswers[currentQuestion.id] = $target.attr('data-answer');
            updateNextButtonState();
            updateHint(false);
        });

        // text / date / number: input の変化
        $answerArea.on('input', '[data-input-answer]', function () {
            var $input = $(this);
            var currentQuestion = questionsById[currentQuestionId];
            if (currentQuestion) {
                selectedAnswers[currentQuestion.id] = $.trim($input.val() || '');
            }
            updateNextButtonState();
            updateHint(false);
        });
    }

    // ── 次へボタン ───────────────────────────────
    function initNextButton() {
        var $nextBtn = $('.question-card__next-button');
        if ($nextBtn.length === 0) return;

        $nextBtn.on('click', function () {
            if (!isCurrentQuestionAnswered()) {
                updateHint(true);
                return;
            }

            var nextId = getNextQuestionId();
            if (nextId === null || nextId === undefined) {
                finalizeAndMoveToRoadmap();
                return;
            }

            // 現在の状態をスタックに積んで次の質問へ
            questionHistory.push({ id: currentQuestionId, number: questionNumber });
            currentQuestionId = nextId;
            questionNumber += 1;
            renderQuestion();
        });
    }

    // ── 次の質問 ID を分岐ロジックで決定 ─────────
    function getNextQuestionId() {
        var q = questionsById[currentQuestionId];
        if (!q) return null;

        if (q.type === 'choice') {
            // 選択された選択肢の override_next_question_id を優先
            var selectedOptionId = selectedAnswers[q.id];
            var selectedOption = (q.options || []).find(function (o) {
                return String(o.id) === String(selectedOptionId);
            });
            if (
                selectedOption &&
                selectedOption.override_next_question_id !== null &&
                selectedOption.override_next_question_id !== undefined
            ) {
                return selectedOption.override_next_question_id;
            }
        }
        // 分岐なし → 質問に設定された next_question_id
        return q.next_question_id !== undefined ? q.next_question_id : null;
    }

    // ── 和暦ピッカー ────────────────────────────
    var ERAS = [
        { name: '令和', start: 2019, startMonth: 5,  startDay: 1  },
    ];
    var ERA_END_YEAR = {
        '令和': new Date().getFullYear() + 1,
    };

    function _warekiToGregorian(eraName, warekiYear, month, day) {
        var era = ERAS.find(function (e) { return e.name === eraName; });
        if (!era || !warekiYear || !month || !day) return '';
        var year = era.start + Number(warekiYear) - 1;
        return year + '-' + String(month).padStart(2, '0') + '-' + String(day).padStart(2, '0');
    }

    function _gregorianToWareki(isoDate) {
        if (!isoDate) return null;
        var parts = isoDate.split('-');
        if (parts.length !== 3) return null;
        var year = Number(parts[0]), month = Number(parts[1]), day = Number(parts[2]);
        for (var i = 0; i < ERAS.length; i++) {
            var era = ERAS[i];
            var eraYear = year - era.start + 1;
            if (eraYear >= 1) {
                return { era: era.name, year: eraYear, month: month, day: day };
            }
        }
        return null;
    }

    function _buildWarekiPicker($answerArea, savedValue, questionId) {
        var saved = _gregorianToWareki(savedValue);
        var currentEraName = '令和';
        var era = ERAS[0];
        var maxYear = ERA_END_YEAR[currentEraName] - era.start + 1;

        var $wrapper = $('<div class="wareki-picker"></div>');

        // 元号（令和固定）
        var $eraLabel = $('<span class="wareki-era-label">令和</span>');
        var $eraSelect = $('<input>', { type: 'hidden', 'class': 'wareki-era', val: '令和' });

        // 年
        var $yearSelect = $('<select class="wareki-year"></select>');
        $yearSelect.append($('<option>', { value: '', text: '年' }));
        for (var y = 1; y <= maxYear; y++) {
            var $yOpt = $('<option>', { value: y, text: y });
            if (saved && saved.year === y) $yOpt.attr('selected', true);
            $yearSelect.append($yOpt);
        }

        // 月
        var $monthSelect = $('<select class="wareki-month"></select>');
        $monthSelect.append($('<option>', { value: '', text: '月' }));
        for (var m = 1; m <= 12; m++) {
            var $mOpt = $('<option>', { value: m, text: m });
            if (saved && saved.month === m) $mOpt.attr('selected', true);
            $monthSelect.append($mOpt);
        }

        // 日
        var $daySelect = $('<select class="wareki-day"></select>');
        $daySelect.append($('<option>', { value: '', text: '日' }));
        for (var d = 1; d <= 31; d++) {
            var $dOpt = $('<option>', { value: d, text: d });
            if (saved && saved.day === d) $dOpt.attr('selected', true);
            $daySelect.append($dOpt);
        }

        // 隠し input（data-input-answer で既存の input イベントを拾う）
        var $hidden = $('<input>', {
            type: 'hidden',
            'data-input-answer': '1',
            val: savedValue || '',
        });

        function syncHidden() {
            var eraName = '令和';
            var eraObj  = ERAS[0];
            var newMax = ERA_END_YEAR[eraName] - eraObj.start + 1;
            var prevYear = $yearSelect.val();
            $yearSelect.empty();
            $yearSelect.append($('<option>', { value: '', text: '年' }));
            for (var yi = 1; yi <= newMax; yi++) {
                var $o = $('<option>', { value: yi, text: yi });
                if (String(yi) === String(prevYear)) $o.attr('selected', true);
                $yearSelect.append($o);
            }

            var iso = _warekiToGregorian(
                eraName,
                $yearSelect.val(),
                $monthSelect.val(),
                $daySelect.val()
            );
            $hidden.val(iso);
            // input イベントを発火して既存のリスナーに通知
            $hidden.trigger('input');
        }

        $yearSelect.on('change', syncHidden);
        $monthSelect.on('change', syncHidden);
        $daySelect.on('change', syncHidden);

        $wrapper
            .append($eraLabel)
            .append($eraSelect)
            .append($('<span class="wareki-label"> </span>'))
            .append($yearSelect)
            .append($('<span class="wareki-label">年</span>'))
            .append($monthSelect)
            .append($('<span class="wareki-label">月</span>'))
            .append($daySelect)
            .append($('<span class="wareki-label">日</span>'))
            .append($hidden);

        $answerArea.append($wrapper);
    }

    // ── 質問カードのレンダリング ─────────────────
    function renderQuestion() {
        var currentQuestion = questionsById[currentQuestionId];
        var $questionNum = $('.question-card__number');
        var $questionTitle = $('.question-card__title');
        var $answerArea = $('.question-card__answer-options');
        var $nextBtn = $('.question-card__next-button');

        if (!currentQuestion || $questionNum.length === 0 || $questionTitle.length === 0 || $answerArea.length === 0 || $nextBtn.length === 0) return;

        $questionNum.text('Q' + String(questionNumber));
        $questionTitle.text(currentQuestion.question);
        $answerArea.empty();

        if (currentQuestion.type === 'choice') {
            // 選択肢が 7個以上ならセレクトボックス、それ以下はボタン
            var useSelect = currentQuestion.options && currentQuestion.options.length >= 7;
            if (useSelect) {
                var $select = $('<select/>', {
                    class: 'question-card__answer-select',
                    'data-input-answer': '1',
                });
                $select.append($('<option/>', { value: '', text: '選択してください' }));
                $.each(currentQuestion.options, function (_, option) {
                    var $opt = $('<option/>', {
                        value: String(option.id),
                        text: option.label,
                    });
                    if (String(selectedAnswers[currentQuestion.id]) === String(option.id)) {
                        $opt.attr('selected', true);
                    }
                    $select.append($opt);
                });
                $select.on('change', function () {
                    var val = $(this).val();
                    if (val) {
                        selectedAnswers[currentQuestion.id] = val;
                    } else {
                        delete selectedAnswers[currentQuestion.id];
                    }
                    updateNextButtonState();
                });
                $answerArea.append($select);
            } else {
                // 選択肢ボタン
                $.each(currentQuestion.options, function (_, option) {
                    var $button = $('<button/>', {
                        type: 'button',
                        class: 'question-card__answer-option',
                        'data-answer': String(option.id),
                        text: option.label,
                    });
                    if (String(selectedAnswers[currentQuestion.id]) === String(option.id)) {
                        $button.addClass('is-selected');
                    }
                    $answerArea.append($button);
                });
            }
        } else if (currentQuestion.type === 'date') {
            // 和暦ピッカー
            _buildWarekiPicker($answerArea, selectedAnswers[currentQuestion.id] || '', currentQuestion.id);
        } else if (currentQuestion.type === 'date_western') {
            // 西暦カレンダーピッカー（YYYY-MM-DD）
            var $dateInput = $('<input/>', {
                type: 'date',
                class: 'question-card__answer-input',
                'data-input-answer': '1',
                val: selectedAnswers[currentQuestion.id] || '',
            });
            $answerArea.append($dateInput);
        } else {
            // テキスト・数値 入力フィールド
            var inputTypeMap = { text: 'text', number: 'number' };
            var $inputEl = $('<input/>', {
                type: inputTypeMap[currentQuestion.type] || 'text',
                class: 'question-card__answer-input',
                'data-input-answer': '1',
                val: selectedAnswers[currentQuestion.id] || '',
            });
            if (currentQuestion.type === 'text') {
                $inputEl.attr('placeholder', '入力してください');
            }
            $answerArea.append($inputEl);
        }

        // next_question_id が null なら最終質問 → 「完了」
        var isLast = (currentQuestion.next_question_id === null || currentQuestion.next_question_id === undefined);
        $nextBtn.text(isLast ? '完了' : '次へ');
        updateNextButtonState();
        updateHint(false);
    }

    // ── 回答済み判定 ─────────────────────────────
    function isCurrentQuestionAnswered() {
        var q = questionsById[currentQuestionId];
        if (!q) return false;
        var val = selectedAnswers[q.id];
        return val !== undefined && val !== null && String(val).trim() !== '';
    }

    // ── ヒントテキスト更新 ───────────────────────
    function updateHint(hasError) {
        var $hint = $('.question-card__hint');
        if ($hint.length === 0) return;

        if (hasError) {
            $hint.text('回答を入力または選択してください').css('color', '#ef4444');
            return;
        }
        $hint.text('該当する回答を選択してください').css('color', '#8f8f95');
    }

    // ── 次へボタンの活性状態 ────────────────────
    function updateNextButtonState() {
        var $nextBtn = $('.question-card__next-button');
        if ($nextBtn.length === 0) return;
        $nextBtn.toggleClass('is-inactive', !isCurrentQuestionAnswered());
    }

    // ── 完了 → ロードマップへ遷移 ────────────────
    function finalizeAndMoveToRoadmap() {
        // 回答済みの質問のみ保存
        var answerPayload = $.map(Object.keys(selectedAnswers), function (qId) {
            var q = questionsById[Number(qId)];
            return {
                questionId: Number(qId),
                answer: selectedAnswers[qId],
                pdf_field: q ? (q.pdf_field || null) : null,
            };
        });

        sessionStorage.setItem('questionAnswers', JSON.stringify(answerPayload));
        sessionStorage.setItem('flowKey', window.FLOW_KEY || '');

        // pdf_field → answer_value のマップを別途保存（PDF入力用）
        var pdfFieldMap = {};
        $.each(answerPayload, function (_, item) {
            if (item.pdf_field) {
                pdfFieldMap[item.pdf_field] = item.answer;
            }
        });
        sessionStorage.setItem('pdfFieldMap', JSON.stringify(pdfFieldMap));

        var roadmapUrl = $('.question-main').attr('data-roadmap-url') || '/roadmap-creating';

        // DB への保存（ログイン中のみ反映。未ログインでも画面遷移は続行）
        $.ajax({
            url: '/save-answers',
            method: 'POST',
            contentType: 'application/json',
            data: JSON.stringify({
                flow_key: window.FLOW_KEY || '',
                answers: answerPayload,
            }),
        }).always(function () {
            window.location.href = roadmapUrl;
        });
    }
})(jQuery);
