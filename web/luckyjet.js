class LuckyJetGame {
    constructor() {
        this.rounds = [];
        this.currentRound = null;
    }

    startRound(roundId) {
        this.currentRound = {
            id: roundId,
            coeffs: [],
            startTime: Date.now(),
            endTime: null
        };
    }

    addCoeff(value) {
        if (this.currentRound) {
            this.currentRound.coeffs.push(value);
        }
    }

    endRound() {
        if (this.currentRound) {
            this.currentRound.endTime = Date.now();
            this.rounds.push(this.currentRound);
            this.currentRound = null;
        }
    }

    getLastRound() {
        if (this.rounds.length > 0) {
            return this.rounds[this.rounds.length - 1];
        }
        return null;
    }

    getStatistics() {
        return this.rounds.map(r => ({
            roundId: r.id,
            coeffs: r.coeffs,
            duration: r.endTime ? (r.endTime - r.startTime) / 1000 : null
        }));
    }
}

// Browser sahifasida ishlatish uchun
window.luckyJetGame = new LuckyJetGame();
