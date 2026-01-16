from selenium import webdriver
from selenium_stealth import stealth
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from time import sleep
import pandas as pd


class WebBrowser:
    """Creating the web driver class"""
    def __init__(self):
        self.chrome_options = webdriver.ChromeOptions()
        self.driver = self.create_driver()

    def create_options(self):
        arg_window_size = '--window-size=1000,800'
        self.chrome_options.add_argument(arg_window_size)
        self.chrome_options.add_argument('start-maximized')
        self.chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        self.chrome_options.add_experimental_option('excludeSwitches',
                                                    ['enable-automation'])
        self.chrome_options.add_experimental_option('useAutomationExtension',
                                                    False)
        return self.chrome_options

    def create_driver(self):
        self.create_options()
        driver = webdriver.Chrome(options=self.chrome_options)
        stealth(
            driver,
            user_agent=
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
            'Chrome/83.0.4103.53 Safari/537.36',
            languages=['en-US', 'en'],
            vendor='Google Inc.',
            platform='Win32',
            webgl_vendor='Intel Inc.',
            renderer='Intel Iris OpenGL Engine',
            fix_hairline=False,
            run_on_insecure_origins=False,
        )
        return driver

    def quit(self):
        self.driver.quit()

    def validate_field(self, field):
        if field:
            x = field
            if x == "-" or x == "1X" or x == "X2" or x == "12":
                field = None
        else:
            field = None
        return field


class Bookmakers(WebBrowser):
    
    def __init__(self):
        super().__init__()
        self.dfs_1X2 = []
        self.dfs_double_chance = []
        self.dfs_total_goals = []
        self.dfs_btts = []
        self.dfs_dnb = []
        self.dfs_odd_even = []
        self.fixture_list = []
        self.url_sportybet = 'https://www.sportybet.com/ng/sport/football/upcoming?time=24'
        self.url_bet9ja = 'https://web.bet9ja.com/Sport/OddsToday.aspx?IDSport=590'
        self.url_betking = 'https://www.betking.com/sports/s/event/date/0/1/0/0'
        self.url_betway = 'https://www.betway.com.ng/sport'
        
    def bookmakers(self):
        try:
            self.betking()
            self.bet9ja()
            self.sportybet()
            self.betway()
        except Exception as e:
            print(e)
            print("[ERROR!] - Something Went Wrong, Scraping Incomplete... Please Try Again.")
            
    def create_df_1X2(self):
        df = pd.concat(self.dfs_1X2)
        df['1'] = pd.to_numeric(df['1'], errors='coerce')
        df['X'] = pd.to_numeric(df['X'], errors='coerce')
        df['2'] = pd.to_numeric(df['2'], errors='coerce')
        return df
  
    def create_df_double_chance(self):
        df = pd.concat(self.dfs_double_chance)
        df['1X'] = pd.to_numeric(df['1X'], errors='coerce')
        df['12'] = pd.to_numeric(df['12'], errors='coerce')
        df['X2'] = pd.to_numeric(df['X2'], errors='coerce')
        return df
    
    def create_df_total_goals(self):
        df = pd.concat(self.dfs_total_goals)
        df['Over'] = pd.to_numeric(df['Over'], errors='coerce')
        df['Under'] = pd.to_numeric(df['Under'], errors='coerce')
        return df
    
    def create_df_btts(self):
        df = pd.concat(self.dfs_btts)
        df['GG'] = pd.to_numeric(df['GG'], errors='coerce')
        df['NG'] = pd.to_numeric(df['NG'], errors='coerce') 
        return df
    
    def create_df_dnb(self):
        df = pd.concat(self.dfs_dnb)
        df['1 DNB'] = pd.to_numeric(df['1 DNB'], errors='coerce')
        df['2 DNB'] = pd.to_numeric(df['2 DNB'], errors='coerce')  
        return df
    
    def create_df_odd_even(self):
        df = pd.concat(self.dfs_odd_even)
        df['Odd'] = pd.to_numeric(df['Odd'], errors='coerce')
        df['Even'] = pd.to_numeric(df['Even'], errors='coerce') 
        return df 
      
    def betking(self):
        self.driver.get(self.url_betking)
        print("Connecting to Betking")
        sleep(5)
        try:
            cookies = self.driver.find_element(By.XPATH, '//a[@id="cookieBoxClose"]')
            cookies.click()
        except:
            pass
        data_1X2 = []
        data_double_chance = []
        data_total_goals = []
        data_btts = []
        data_dnb = []
        data_odd_even = []
        home_odds = []
        draw_odds = []
        away_odds = []
        home_or_draw_odds = []
        home_or_away_odds = []
        away_or_draw_odds = []
        over_odds = []
        under_odds = []
        events = self.driver.find_elements(By.XPATH, '//span[@ng-mouseleave="sportsCtrl.cancelEventPerc()"]')      
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@ng-if="(odd != null && odd.isOddValue)"] | //div[@ng-if="odd == null"]')]
        odds = [odds[x:x+8] for x in range(0, len(odds), 8)]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//td[@class="eventDate col-1"]')]
        btts_elem = self.driver.find_element(By.XPATH, '//div[text()="GG/NG"]')
        btts_elem.click()
        sleep(5)
        for event in range(len(events)):
            try:
                home_odd = odds[event][0]
                home_odds.append(home_odd)
                draw_odd = odds[event][1]
                draw_odds.append(draw_odd)
                away_odd = odds[event][2]
                away_odds.append(away_odd)
                home_or_draw_odd = odds[event][3]
                home_or_draw_odds.append(home_or_draw_odd)
                home_or_away_odd = odds[event][4]
                home_or_away_odds.append(home_or_away_odd)
                away_or_draw_odd = odds[event][5]
                away_or_draw_odds.append(away_or_draw_odd)
                over_odd = odds[event][6]
                over_odds.append(over_odd)
                under_odd = odds[event][7]
                under_odds.append(under_odd)
            except IndexError:
                continue
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                home_win = home_odds[event]
                draw = draw_odds[event]
                away_win = away_odds[event]
                home_or_draw = home_or_draw_odds[event]
                home_or_away = home_or_away_odds[event]
                away_or_draw = away_or_draw_odds[event]
                over = over_odds[event]
                under = under_odds[event]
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
            over = self.validate_field(over)
            under = self.validate_field(under)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "1": home_win,
                "X": draw,
                "2": away_win,
            }
            data_1X2.append(data)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "1X": home_or_draw,
                "12": home_or_away,
                "X2": away_or_draw,            
            }
            data_double_chance.append(data)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "Over": over,
                "Under": under,            
            }
            data_total_goals.append(data)
        events = self.driver.find_elements(By.XPATH, '//span[@ng-mouseleave="sportsCtrl.cancelEventPerc()"]')      
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        btts_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@ng-if="(odd != null && odd.isOddValue)"] | //div[@ng-if="odd == null"]')]
        btts_odds = [btts_odds[x:x+2] for x in range(0, len(btts_odds), 2)]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//td[@class="eventDate col-1"]')]
        dnb_elem = self.driver.find_element(By.XPATH, '//div[text()="DNB"]')
        dnb_elem.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                btts_gg = btts_odds[event][0]
                btts_ng = btts_odds[event][1]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            btts_gg = self.validate_field(btts_gg)
            btts_ng = self.validate_field(btts_ng)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "GG": btts_gg,
                "NG": btts_ng,
            }
            data_btts.append(data) 
        events = self.driver.find_elements(By.XPATH, '//span[@ng-mouseleave="sportsCtrl.cancelEventPerc()"]')      
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        dnb_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@ng-if="(odd != null && odd.isOddValue)"] | //div[@ng-if="odd == null"]')]
        dnb_odds = [dnb_odds[x:x+2] for x in range(0, len(dnb_odds), 2)]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//td[@class="eventDate col-1"]')]
        odd_even_elem = self.driver.find_element(By.XPATH, '//div[text()="Odd/Even"]')
        odd_even_elem.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                dnb_1 = dnb_odds[event][0]
                dnb_2 = dnb_odds[event][1]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            dnb_1 = self.validate_field(dnb_1)
            dnb_2 = self.validate_field(dnb_2)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "1 DNB": dnb_1,
                "2 DNB": dnb_2,
            }
            data_dnb.append(data)
        events = self.driver.find_elements(By.XPATH, '//span[@ng-mouseleave="sportsCtrl.cancelEventPerc()"]')      
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        odd_even_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@ng-if="(odd != null && odd.isOddValue)"] | //div[@ng-if="odd == null"]')]
        odd_even_odds = [odd_even_odds[x:x+2] for x in range(0, len(odd_even_odds), 2)]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//td[@class="eventDate col-1"]')]
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                odd = odd_even_odds[event][0]
                even = odd_even_odds[event][1]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            odd = self.validate_field(odd)
            even = self.validate_field(even)
            data = {
                "Bookmaker": "Betking",
                "Time": event_time,
                "Fixtures": fixture,
                "Odd": odd,
                "Even": even,
            }
            data_odd_even.append(data)
        df = pd.DataFrame(data_1X2)
        self.dfs_1X2.append(df)
        df = pd.DataFrame(data_double_chance)
        self.dfs_double_chance.append(df)
        df = pd.DataFrame(data_total_goals)
        self.dfs_total_goals.append(df)
        df = pd.DataFrame(data_btts)
        self.dfs_btts.append(df)
        df = pd.DataFrame(data_dnb)
        self.dfs_dnb.append(df)
        df = pd.DataFrame(data_odd_even)
        self.dfs_odd_even.append(df)
        
    def sportybet(self):    
        self.driver.get(self.url_sportybet)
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
                     
    def bet9ja(self):
        self.driver.get(self.url_bet9ja)
        print("Connecting to Bet9ja")
        try:
            close_ad = WebDriverWait(self.driver, 2).until(EC.element_to_be_clickable((By.XPATH, '//button[@class="novasdk-inbox-app-widget__close"]')))
            close_ad.click()
        except:
            pass
        data_1X2 = []
        data_double_chance = []
        data_total_goals = []
        data_btts = []
        data_dnb = []
        data_odd_even = []
        events = self.driver.find_elements(By.XPATH, '//div[@class="Event ng-binding"]')
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@ng-bind="subEvent.StrOraInizio"]')]
        home_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c1 g1 "]')]
        draw_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c2 g1 "]')]
        away_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c3 g1 "]')]
        home_or_draw_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c4 g1 "] | //div[@class="odd  r1 c4 g0 empty"]')]
        home_or_away_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c5 g1 "] | //div[@class="odd  r1 c5 g0 empty"]')]
        away_or_draw_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c6 g1 "] | //div[@class="odd  r1 c6 g0 empty"]')]
        over_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c7 g1 "] | //div[@class="odd  r1 c7 g0 empty"]')]
        under_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c8 g1 "] | //div[@class="odd  r1 c8 g0 empty"]')]
        btts = self.driver.find_element(By.XPATH, '//span[@class="ng-binding"] [text()="GG / NG"]')
        btts.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                home_win = home_odds[event]
                if '1\n' in home_win:
                    home_win = home_win.replace('1\n', '')
                draw = draw_odds[event]
                if 'X\n' in draw:
                    draw = draw.replace('X\n', '')
                away_win = away_odds[event]
                if '2\n' in away_win:
                    away_win = away_win.replace('2\n', '')
                home_or_draw = home_or_draw_odds[event]
                if '1X\n' in home_or_draw:
                    home_or_draw = home_or_draw.replace('1X\n', '')
                home_or_away = home_or_away_odds[event]
                if '12\n' in home_or_away:
                    home_or_away = home_or_away.replace('12\n', '')
                away_or_draw = away_or_draw_odds[event]
                if 'X2\n' in away_or_draw:
                    away_or_draw = away_or_draw.replace('X2\n', '')
                over = over_odds[event]
                if 'Over\n' in over:
                    over = over.replace('Over\n', '')
                under = under_odds[event]
                if 'Under\n' in under:
                    under = under.replace('Under\n', '')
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
            over = self.validate_field(over)
            under = self.validate_field(under)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "1": home_win,
                "X": draw,
                "2": away_win,
            }
            data_1X2.append(data)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "1X": home_or_draw,
                "12": home_or_away,
                "X2": away_or_draw,
            }
            data_double_chance.append(data)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "Over": over,
                "Under": under,
            }
            data_total_goals.append(data)        
        events = self.driver.find_elements(By.XPATH, '//div[@class="Event ng-binding"]')
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@ng-bind="subEvent.StrOraInizio"]')]
        btts_gg_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c1 g1 "] | //div[@class="odd  r1 c1 g0 empty"]')]
        btts_ng_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c2 g1 "] | //div[@class="odd  r1 c2 g0 empty"]')]
        dnb = self.driver.find_element(By.XPATH, '//span[@class="ng-binding"] [text()="D N B"]')
        dnb.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                btts_gg = btts_gg_odds[event]
                if 'GG\n' in btts_gg:
                    btts_gg = btts_gg.replace('GG\n', '')
                btts_ng = btts_ng_odds[event]
                if 'NG\n' in btts_ng:
                    btts_ng = btts_ng.replace('NG\n', '')
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            btts_gg = self.validate_field(btts_gg)
            btts_ng = self.validate_field(btts_ng)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "GG": btts_gg,
                "NG": btts_ng,
            }
            data_btts.append(data)
        events = self.driver.find_elements(By.XPATH, '//div[@class="Event ng-binding"]')
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@ng-bind="subEvent.StrOraInizio"]')]
        dnb_1_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c1 g1 "] | //div[@class="odd  r1 c1 g0 empty"]')]
        dnb_2_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c2 g1 "] | //div[@class="odd  r1 c2 g0 empty"]')]
        odd_even = self.driver.find_element(By.XPATH, '//span[@class="ng-binding"] [text()="ODD / EVEN"]')
        odd_even.click()
        sleep(5)
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                dnb_1 = dnb_1_odds[event]
                if '1 DNB\n' in dnb_1:
                    dnb_1 = dnb_1.replace('1 DNB\n', '')
                dnb_2 = dnb_2_odds[event]
                if '2 DNB\n' in dnb_2:
                    dnb_2 = dnb_2.replace('2 DNB\n', '')
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            dnb_1 = self.validate_field(dnb_1)
            dnb_2 = self.validate_field(dnb_2)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "1 DNB": dnb_1,
                "2 DNB": dnb_2,
            }
            data_dnb.append(data)
        events = self.driver.find_elements(By.XPATH, '//div[@class="Event ng-binding"]')
        fixtures = [fixture.text.replace('-', 'v') for fixture in events]
        events_time = [elem.text for elem in self.driver.find_elements(By.XPATH, '//span[@ng-bind="subEvent.StrOraInizio"]')]
        odd_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c1 g1 "] | //div[@class="odd  r1 c1 g0 empty"]')]
        even_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="odd  r1 c2 g1 "] | //div[@class="odd  r1 c2 g0 empty"]')]
        for event in range(len(events)):
            try:
                event_time = events_time[event]
                fixture = fixtures[event]
                odd = odd_odds[event]
                if 'Odd\n' in odd:
                    odd = odd.replace('Odd\n', '')
                even = even_odds[event]
                if 'Even\n' in even:
                    even = even.replace('Even\n', '')
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            odd = self.validate_field(odd)
            even = self.validate_field(even)
            data = {
                "Bookmaker": "Bet9ja",
                "Time": event_time,
                "Fixtures": fixture,
                "Odd": odd,
                "Even": even,
            }
            data_odd_even.append(data)  
        df = pd.DataFrame(data_1X2)
        self.dfs_1X2.append(df)
        df = pd.DataFrame(data_double_chance)
        self.dfs_double_chance.append(df)
        df = pd.DataFrame(data_total_goals)
        self.dfs_total_goals.append(df)
        df = pd.DataFrame(data_btts)
        self.dfs_btts.append(df)
        df = pd.DataFrame(data_dnb)
        self.dfs_dnb.append(df)
        df = pd.DataFrame(data_odd_even)
        self.dfs_odd_even.append(df)  

    def betway(self):    
        self.driver.get(self.url_betway)
        print("Connecting to Betway")
        try:
            cookies = WebDriverWait(self.driver, 2).until(EC.element_to_be_clickable((By.XPATH, '//button[@id="cookiePopupClose"]')))
            cookies.click()
        except:
            pass
        data_1X2 = []
        data_double_chance = []
        data_btts = []
        data_dnb = []
        upcoming = WebDriverWait(self.driver, 2).until(EC.element_to_be_clickable((By.XPATH, '//button[@value="upcoming"]')))
        upcoming.click()
        bet_type = self.driver.find_element(By.XPATH, '//div[@class="market-filter-box filtersBox"]')
        bet_type.click()
        outcome_1X2 = self.driver.find_element(By.XPATH, '//span[text()="Match Result (1X2)"]')
        outcome_1X2.click()
        sleep(5)
        events = self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]')
        fixtures = [event.get_attribute("data-eventtitle") for event in events]
        events_time = [event.get_attribute("data-eventdate") for event in events]
        odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div/div/div/div[@class="outcome-pricedecimal "]')]
        odds = [odds[x:x+2] for x in range(0, len(odds), 2)]
        draw_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div[@data-elementtype="outcomeRow"]/div[@class="outcomeBtnShort outcomebuttonDivoutcomeBtnShort outcomebuttonDiv"]/div/div[@class="outcome-pricedecimal drawPriceDecimal"]')]
        bet_type.click()
        outcome_double_chance = self.driver.find_element(By.XPATH, '//span[text()="Double Chance"]')
        outcome_double_chance.click() 
        for event in range(len(events)):
            try:
                event_time = events_time[event].split(' ')
                event_time = event_time[1]
                fixture = fixtures[event]
                home_win = odds[event][0]
                away_win = odds[event][1]
                draw = draw_odds[event]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            home_win = self.validate_field(home_win)
            draw = self.validate_field(draw)
            away_win = self.validate_field(away_win)
            data = {
                "Bookmaker": "Betway",
                "Time": event_time,
                "Fixtures": fixture,
                "1": home_win,
                "X": draw,
                "2": away_win,
            }
            data_1X2.append(data)  
        sleep(5)
        events = self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]')
        fixtures = [event.get_attribute("data-eventtitle") for event in events]
        events_time = [event.get_attribute("data-eventdate") for event in events]
        double_chances_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div/div/div/div[@class="outcome-pricedecimal "]')]
        double_chances_odds = [double_chances_odds[x:x+3] for x in range(0, len(double_chances_odds), 3)]
        bet_type.click()
        outcome_btts = self.driver.find_element(By.XPATH, '//span[text()="Both Teams to Score (GG/NG)"]')
        outcome_btts.click()
        for event in range(len(events)):
            try:
                event_time = events_time[event].split(' ')
                event_time = event_time[1]
                fixture = fixtures[event]
                home_or_draw = double_chances_odds[event][0]
                home_or_away = double_chances_odds[event][1]
                away_or_draw = double_chances_odds[event][2]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            home_or_draw = self.validate_field(home_or_draw)
            home_or_away = self.validate_field(home_or_away)
            away_or_draw = self.validate_field(away_or_draw)
            data = {
                "Bookmaker": "Betway",
                "Time": event_time,
                "Fixtures": fixture,
                "1X": home_or_draw,
                "12": home_or_away,
                "X2": away_or_draw,
            }
            data_double_chance.append(data)
        sleep(5)
        events = self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]')
        fixtures = [event.get_attribute("data-eventtitle") for event in events]
        events_time = [event.get_attribute("data-eventdate") for event in events]
        btts_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div/div/div/div[@class="outcome-pricedecimal "]')]        
        btts_odds = [btts_odds[x:x+2] for x in range(0, len(btts_odds), 2)]
        bet_type.click()
        outcome_dnb = self.driver.find_element(By.XPATH, '//span[text()="Draw No Bet"]')
        outcome_dnb.click()  
        for event in range(len(events)):
            try:
                event_time = events_time[event].split(' ')
                event_time = event_time[1]
                fixture = fixtures[event]
                btts_gg = btts_odds[event][0]
                btts_ng = btts_odds[event][1]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            btts_gg = self.validate_field(btts_gg)
            btts_ng = self.validate_field(btts_ng) 
            data = {
                "Bookmaker": "Betway",
                "Time": event_time,
                "Fixtures": fixture,
                "GG": btts_gg,
                "NG": btts_ng,
            }
            data_btts.append(data)  
        sleep(5)
        events = self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]')
        fixtures = [event.get_attribute("data-eventtitle") for event in events]
        events_time = [event.get_attribute("data-eventdate") for event in events]
        dnb_odds = [elem.text for elem in self.driver.find_elements(By.XPATH, '//div[@class="row eventRow"]/div/div/div/div[@class="outcome-pricedecimal "]')]        
        dnb_odds = [dnb_odds[x:x+2] for x in range(0, len(dnb_odds), 2)]
        for event in range(len(events)):
            try:
                event_time = events_time[event].split(' ')
                event_time = event_time[1]
                fixture = fixtures[event]
                dnb_1 = dnb_odds[event][0]
                dnb_2 = dnb_odds[event][1]
            except IndexError:
                continue
            event_time = self.validate_field(event_time)
            fixture = self.validate_field(fixture)
            dnb_1 = self.validate_field(dnb_1)
            dnb_2 = self.validate_field(dnb_2)
            data = {
                "Bookmaker": "Betway",
                "Time": event_time,
                "Fixtures": fixture,
                "1 DNB": dnb_1,
                "2 DNB": dnb_2,
            }
            data_dnb.append(data)
        df = pd.DataFrame(data_1X2)
        self.dfs_1X2.append(df)
        df = pd.DataFrame(data_double_chance)
        self.dfs_double_chance.append(df)
        df = pd.DataFrame(data_btts)
        self.dfs_btts.append(df)
        df = pd.DataFrame(data_dnb)
        self.dfs_dnb.append(df)
