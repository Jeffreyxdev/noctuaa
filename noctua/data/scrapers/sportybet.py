from ..base_scraper import BaseScraper
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from time import sleep
import pandas as pd

class SportyBetScraper(BaseScraper):
    def __init__(self):
        super().__init__()
        self.url = 'https://www.sportybet.com/ng/sport/football/upcoming?time=24'
        
    def scrape(self):    
        self.driver.get(self.url)
        print("Connecting to Sportybet")
        data_1X2 = []
        data_double_chance = []
        data_total_goals = []
        data_btts = []
        data_dnb = []
        data_odd_even = []
        events_time = []
        fixtures = []
        home_odds = []
        draw_odds = []
        away_odds = []
        home_or_draw_odds = []
        home_or_away_odds = []
        away_or_draw_odds = []
        over_odds = []
        under_odds = []
        goals_option = []
        btts_gg_odds = []
        btts_ng_odds = []
        dnb_1_odds = []
        dnb_2_odds = []
        odd_odds = []
        even_odds = []
        is_on = True  
        while is_on:
            sleep(10)
            events = [fixture.get_attribute('title').replace('vs', 'v') for fixture in self.driver.find_elements(By.XPATH, '//div[@class="teams"]')]
            times = [time.text for time in self.driver.find_elements(By.XPATH, '//div[@class="clock-time"]')]
            goals = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@class="af-select-input"] | //div[@class="m-outcome m-outcome--disabled specifiers-select"]')]
            odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@class="m-outcome-odds"] | //div[@class="m-outcome--disabled m-outcome"] | //span[@class="m-outcome-odds m-icon-lock"]')]
            odds = [odds[x:x+5] for x in range(0, len(odds), 5)]
            double_chances = self.driver.find_elements(By.XPATH, '//div[@class="market-item"] [text()=" Double Chance "]')
            for elem in double_chances:
                elem.click()
                sleep(0.1)
            for event in range(len(events)):
                try:
                    event_time = times[event]
                    events_time.append(event_time)
                    fixture = events[event]
                    fixtures.append(fixture)
                    home_odd = odds[event][0]
                    home_odds.append(home_odd)
                    draw_odd = odds[event][1]
                    draw_odds.append(draw_odd)
                    away_odd = odds[event][2]
                    away_odds.append(away_odd)
                    goals_opt = goals[event]
                    goals_option.append(goals_opt)
                    over_odd = odds[event][3]
                    over_odds.append(over_odd)
                    under_odd = odds[event][4]
                    under_odds.append(under_odd)
                except IndexError:
                    continue
            sleep(2)
            double_chances_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@class="m-outcome-odds"] | //div[@class="m-outcome--disabled m-outcome"] | //span[@class="m-outcome-odds m-icon-lock"]')]
            double_chances_odds = [double_chances_odds[x:x+3] for x in range(0, len(double_chances_odds), 3)]
            view = self.driver.find_element(By.XPATH, '//span[text()="Upcoming Games"]')
            view.location_once_scrolled_into_view
            btts = self.driver.find_elements(By.XPATH, '//div[@class="market-item"] [text()=" GG/NG "]')
            for elem in btts:
                elem.click()
                sleep(0.1)
            for event in range(len(events)):
                try:
                    home_or_draw = double_chances_odds[event][0]
                    home_or_draw_odds.append(home_or_draw)
                    home_or_away = double_chances_odds[event][1]
                    home_or_away_odds.append(home_or_away)
                    away_or_draw = double_chances_odds[event][2]
                    away_or_draw_odds.append(away_or_draw)
                except IndexError:
                    continue
            sleep(2)
            btts_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@class="m-outcome-odds"] | //div[@class="m-outcome--disabled m-outcome"] | //span[@class="m-outcome-odds m-icon-lock"]')]
            btts_odds = [btts_odds[x:x+2] for x in range(0, len(btts_odds), 2)]
            view = self.driver.find_element(By.XPATH, '//span[text()="Upcoming Games"]')
            view.location_once_scrolled_into_view
            dnb = self.driver.find_elements(By.XPATH, '//div[@class="market-item"] [text()=" Draw No Bet "]')
            for elem in dnb:
                elem.click()
                sleep(0.1)
            for event in range(len(events)):
                try:
                    btts_gg = btts_odds[event][0]
                    btts_gg_odds.append(btts_gg)
                    btts_ng = btts_odds[event][1]
                    btts_ng_odds.append(btts_ng)
                except IndexError:
                    continue
            sleep(2)
            dnb_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@class="m-outcome-odds"] | //div[@class="m-outcome--disabled m-outcome"] | //span[@class="m-outcome-odds m-icon-lock"]')]
            dnb_odds = [dnb_odds[x:x+2] for x in range(0, len(dnb_odds), 2)]
            view = self.driver.find_element(By.XPATH, '//span[text()="Upcoming Games"]')
            view.location_once_scrolled_into_view
            other_markets = self.driver.find_elements(By.XPATH, '//div[@class="market-item m-select-market"]')
            odd_even = self.driver.find_elements(By.XPATH, '//div[@class="market-item m-select-market"]/ul/li[contains(text(), "Odd/Even")]')
            for elem in range(len(other_markets)):
                other_markets[elem].click()
                odd_even[elem].click()
                sleep(0.1)
            for event in range(len(events)):
                try:
                    dnb_1 = dnb_odds[event][0]
                    dnb_1_odds.append(dnb_1)
                    dnb_2 = dnb_odds[event][1]
                    dnb_2_odds.append(dnb_2)
                except IndexError:
                    continue
            sleep(2)
            odd_even_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@class="m-outcome-odds"] | //div[@class="m-outcome--disabled m-outcome"] | //span[@class="m-outcome-odds m-icon-lock"]')]
            odd_even_odds = [odd_even_odds[x:x+2] for x in range(0, len(odd_even_odds), 2)]
            for event in range(len(events)):
                try:
                    odd = odd_even_odds[event][0]
                    odd_odds.append(odd)
                    even = odd_even_odds[event][1]
                    even_odds.append(even)
                except IndexError:
                    continue
            try:
                last_page = WebDriverWait(self.driver, 2).until(EC.presence_of_element_located((By.XPATH, '//span[@class="pageNum icon-next icon-disabled"]')))
                if last_page:
                    is_on = False
            except:
                next_page = self.driver.find_element(By.XPATH, '//span[@class="pageNum icon-next"]')
                next_page.click()
                is_on = True        
        for event in range(len(events_time)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                home_win = home_odds[event]
                draw = draw_odds[event]
                away_win = away_odds[event]
                home_or_draw = home_or_draw_odds[event]
                home_or_away = home_or_away_odds[event]
                away_or_draw = away_or_draw_odds[event]
                goals_opt = goals_option[event]
                over = over_odds[event]
                under = under_odds[event]
                btts_gg = btts_gg_odds[event]
                btts_ng = btts_ng_odds[event]
                dnb_1 = dnb_1_odds[event]
                dnb_2 = dnb_2_odds[event]
                odd = odd_odds[event]
                even = even_odds[event]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            home_win = self.validate_field(home_win)
            draw = self.validate_field(draw)
            away_win = self.validate_field(away_win)
            home_or_draw = self.validate_field(home_or_draw)
            home_or_away = self.validate_field(home_or_away)
            away_or_draw = self.validate_field(away_or_draw)
            goals_opt = self.validate_field(goals_opt)
            over = self.validate_field(over)
            under = self.validate_field(under)
            btts_gg = self.validate_field(btts_gg)
            btts_ng = self.validate_field(btts_ng)
            dnb_1 = self.validate_field(dnb_1)
            dnb_2 = self.validate_field(dnb_2)
            odd = self.validate_field(odd)
            even = self.validate_field(even)
            data = {
                "Bookmaker": "Sportybet",
                "Time": event_time,
                "Fixtures": fixture,
                "1": home_win,
                "X": draw,
                "2": away_win,
            }
            data_1X2.append(data)
            data = {
                "Bookmaker": "Sportybet",
                "Time": event_time,
                "Fixtures": fixture,
                "1X": home_or_draw,
                "12": home_or_away,
                "X2": away_or_draw,            
            }
            data_double_chance.append(data)
            data = {
                "Bookmaker": "Sportybet",
                "Time": event_time,
                "Fixtures": fixture,
                "Over": over,
                "Under": under,
                "Total goals": goals_opt,
            }
            data_total_goals.append(data)
            data = {
                "Bookmaker": "Sportybet",
                "Time": event_time,
                "Fixtures": fixture,
                "GG": btts_gg,
                "NG": btts_ng,
            }
            data_btts.append(data)
            data = {
                "Bookmaker": "Sportybet",
                "Time": event_time,
                "Fixtures": fixture,
                "1 DNB": dnb_1,
                "2 DNB": dnb_2,
            }
            data_dnb.append(data)
            data = {
                "Bookmaker": "Sportybet",
                "Time": event_time,
                "Fixtures": fixture,
                "Odd": odd,
                "Even": even,
            }
            data_odd_even.append(data)
        df = pd.DataFrame(data_1X2)
        self.dfs_1X2.append(df)
        df = df.sort_values(by='Time')
        self.fixture_list = [fixture for fixture in df['Fixtures']]
        df = pd.DataFrame(data_double_chance)
        self.dfs_double_chance.append(df)
        df = pd.DataFrame(data_total_goals)
        new_df = df['Total goals'].isin(['2.5'])
        df = df[new_df]
        df.drop(['Total goals'], axis=1, inplace=True)
        self.dfs_total_goals.append(df)
        df = pd.DataFrame(data_btts)
        self.dfs_btts.append(df)
        df = pd.DataFrame(data_dnb)
        self.dfs_dnb.append(df)
        df = pd.DataFrame(data_odd_even)
        self.dfs_odd_even.append(df)
