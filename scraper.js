const puppeteer = require('puppeteer');
const playwright = require('playwright');
const axios = require('axios');
const cheerio = require('cheerio');
require('dotenv').config();

/*
  Fayl vazifasi: Aviator va LuckyJet o'yinlarining HTML sahifasini brauzer orqali ochib,
  raundlar va koeffitsientlarni kuzatish uchun Puppeteer va Playwright yordamida
  statistik tahlilga tayyorlash.
*/

// Puppeteer orqali sahifani ochish va HTML olish funksiyasi
async function fetchPagePuppeteer(url) {
    const browser = await puppeteer.launch({ headless: true });
    const page = await browser.newPage();
    await page.goto(url, { waitUntil: 'networkidle2' });
    const content = await page.content();
    await browser.close();
    return content;
}

// Playwright orqali sahifani ochish va HTML olish funksiyasi
async function fetchPagePlaywright(url) {
    const browser = await playwright.chromium.launch({ headless: true });
    const context = await browser.newContext();
    const page = await context.newPage();
    await page.goto(url, { waitUntil: 'networkidle' });
    const content = await page.content();
    await browser.close();
    return content;
}

// Cheerio yordamida HTMLni parse qilish funksiyasi
function parseGameHTML(html) {
    const $ = cheerio.load(html);
    const rounds = [];
    $('.round').each((i, elem) => {
        rounds.push({
            number: $(elem).find('.round-number').text().trim(),
            coefficient: $(elem).find('.coefficient').text().trim(),
            status: $(elem).find('.status').text().trim()
        });
    });
    return rounds;
}

// Test funksiyasi
async function testScraper(url) {
    try {
        const htmlPuppeteer = await fetchPagePuppeteer(url);
        const htmlPlaywright = await fetchPagePlaywright(url);

        const roundsPuppeteer = parseGameHTML(htmlPuppeteer);
        const roundsPlaywright = parseGameHTML(htmlPlaywright);

        console.log('Puppeteer results:', roundsPuppeteer);
        console.log('Playwright results:', roundsPlaywright);
    } catch (error) {
        console.error('Scraper error:', error);
    }
}

// URL ni env fayldan oladi yoki qo'lda berish mumkin
const GAME_URL = process.env.GAME_URL || 'https://example.com/aviator';
testScraper(GAME_URL);

module.exports = {
    fetchPagePuppeteer,
    fetchPagePlaywright,
    parseGameHTML
};
