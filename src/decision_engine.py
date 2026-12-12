class MessageGuardDecisionEngine:
    def __init__(
        self,
        ensemble_strategy="trust_lr",
        strategy=None,
        enssemble_strategy=None,
    ):
        self.ensemble_strategy = (
            strategy
            or enssemble_strategy
            or ensemble_strategy
        )

    def ensemble_text_predictions(
        self,
        nb_pred,
        lr_pred,
        nb_prob=None,
        lr_prob=None,
    ):
        agreement = nb_pred == lr_pred

        if agreement:
            final_pred = nb_pred
            confidence_note = "Both models agree"
        elif self.ensemble_strategy == "trust_lr":
            final_pred = lr_pred
            confidence_note = "Models disagree - trusted Logistic Regression"
        elif self.ensemble_strategy == "strict":
            final_pred = 0
            confidence_note = "Models disagree - conservative decision (Legitimate)"
        else:
            raise ValueError(
                f"Unknown strategy: {self.ensemble_strategy}"
            )

        return {
            "final_prediction": int(final_pred),
            "nb_prediction": int(nb_pred),
            "lr_prediction": int(lr_pred),
            "agreement": bool(agreement),
            "confidence_note": confidence_note,
            "nb_probability": nb_prob,
            "lr_probability": lr_prob,
        }

    def assess_url_risk(self, url_pred, url_prob=None):
        if url_pred == 1:
            return {
                "url_prediction": 1,
                "risk_level": "high",
                "risk_note": "Suspicious URL pattern detected",
                "probability": float(url_prob) if url_prob is not None else None,
            }

        return {
            "url_prediction": 0,
            "risk_level": "low",
            "risk_note": "No suspicious URL patterns detected",
            "probability": float(url_prob) if url_prob is not None else None,
        }

    def determine_overall_risk(
        self,
        text_result,
        url_result,
        has_url=True,
    ):
        text_pred = text_result["final_prediction"]
        text_label = "Spam" if text_pred == 1 else "Legitimate"

        if not has_url:
            if text_pred == 1:
                overall_risk = "MEDIUM 🟠"
                risk_reason = "Message classified as Spam, but no URL was found to assess."
            else:
                overall_risk = "LOW 🟢"
                risk_reason = "No significant risk indicators detected."
            url_status = "NOT ASSESSED"
            url_risk_display = "No URL in message"
        elif url_result["url_prediction"] == 1:
            overall_risk = "HIGH 🔴"
            risk_reason = "Suspicious URL pattern detected - exercise caution."
            url_status = "SUSPICIOUS ⚠️"
            url_risk_display = "Suspicious URL Pattern"
        elif text_pred == 1:
            overall_risk = "MEDIUM 🟠"
            risk_reason = "Message classified as Spam."
            url_status = "BENIGN ✅"
            url_risk_display = "No URL risk detected"
        else:
            overall_risk = "LOW 🟢"
            risk_reason = "No significant risk indicators detected."
            url_status = "BENIGN ✅"
            url_risk_display = "No URL risk detected"

        return {
            "overall_risk": overall_risk,
            "risk_reason": risk_reason,
            "text_classification": text_label,
            "text_agreement": text_result["agreement"],
            "text_confidence_note": text_result["confidence_note"],
            "url_status": url_status,
            "url_risk_display": url_risk_display,
            "has_url": has_url,
            "disclaimer": "This is an ML-based estimate, not a guarantee of safety.",
        }

    def analyze(
        self,
        nb_pred,
        lr_pred,
        url_pred=None,
        nb_prob=None,
        lr_prob=None,
        url_prob=None,
    ):
        has_url = url_pred is not None
        text_result = self.ensemble_text_predictions(
            nb_pred,
            lr_pred,
            nb_prob,
            lr_prob,
        )

        if has_url:
            url_result = self.assess_url_risk(url_pred, url_prob)
        else:
            url_result = {
                "url_prediction": None,
                "risk_level": "not_assessed",
                "risk_note": "No URL provided",
                "probability": None,
            }

        overall = self.determine_overall_risk(
            text_result,
            url_result,
            has_url,
        )

        return {
            "OVERALL_RISK": overall["overall_risk"],
            "REASON": overall["risk_reason"],
            "TEXT_ANALYSIS": {
                "prediction": overall["text_classification"],
                "models_agreed": overall["text_agreement"],
                "confidence_note": overall["text_confidence_note"],
            },
            "URL_ANALYSIS": {
                "status": overall["url_status"],
                "details": url_result,
            },
            "details": {
                "text_branch": text_result,
                "url_branch": url_result,
                "overall": overall,
            },
        }

    def full_analysis(
        self,
        nb_pred,
        lr_pred,
        url_pred=None,
        nb_prob=None,
        lr_prob=None,
        url_prob=None,
    ):
        return self.analyze(
            nb_pred,
            lr_pred,
            url_pred,
            nb_prob,
            lr_prob,
            url_prob,
        )