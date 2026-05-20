#2 parts, variables to calibrate and reactor layout
import json
from ursina import *


class Config:
    def __init__(self, reactor_cfg_path):
        config = ""
        with open(reactor_cfg_path) as f: config = f.read()
        j = json.loads(config)
        # print(j)

        try:
            self.config = j["config"]
        except Exception:
            #raise warning
            print(f" \"config\" option in file {reactor_cfg_path} is missing, recheck integrity of file. \n using default config")
            self.config = self.get_default_cfg

        try:
            self.layout = j["layout"]
        except Exception:
            #raise warning
            print(f" \"layout\" option in file {reactor_cfg_path} is missing, recheck integrity of file. \n using default layout")
            self.layout = self.get_default_layout

        self.config , missing = self.fill_missing_entries(self.config, self.get_default_cfg())
        if len(missing) != 0:
            #raise warning
            print("Result:", self.config)
            print("\nMissing entries:")
            for entry in range(len(missing)):
                print(f"- {missing[entry][0]} missing : replaced with {missing[entry][1]}")
        
        return


    def get_config(self):
        return self.config

    def get_layout(self):
        return self.layout

    def get_default_cfg(self):
        return {
            "fast_neutron_speed": 10,
            "thermal_neutron_speed": 5,
            # "water_heat_rate": 1.0,
            #water heats by 20u/s, after 80u turns to steam, a neutron passes and heats water by 20u
            "thermal_neutron_heat_rate" : 20,
            "SKALA" : {
                "auto_min": 80, #neutrons below 80, skala sends control rods up, above sends it down
                "auto_max": 100, #if neutrons between 80-100, stand in neutral
                "output_speed": 10 #10 chars/s on terminal output
            },
            "fissile_fuel_condensation": 5,
            "spontaneous_emission_rate": 5,
            "control_rods" : {
                "control_rods_speed": 1,
                "max_select" : 4,
            },
            "coolant" : {
                "water_cool_rate": 20,
                "water_void_threshold": 80,
                "MCP": {
                    "max": 4,
                    "L": 1,
                    "R": 1 
                }
            }
        }
    
    def get_default_layout(self):
        g = { "reactor_layout" : [
                {
                    "type" : "fuel",
                    "id" : 1
                },
                {
                    "type" : "fuel",
                    "id" : 2
                },
                {
                    "type" : "fuel",
                    "id" : 3
                },
                {
                    "type" : "control",
                    "id" : 4
                },
                {
                    "type" : "fuel",
                    "id" : 5
                },
                {
                    "type" : "fuel",
                    "id" : 6
                },
                {
                    "type" : "fuel",
                    "id" : 7
                },
                {
                    "type" : "control",
                    "id" : 8
                },
                {
                    "type" : "fuel",
                    "id" : 9
                },
                {
                    "type" : "fuel",
                    "id" : 10
                },
                {
                    "type" : "fuel",
                    "id" : 11
                },
                {
                    "type" : "control",
                    "id" : 12
                },
                {
                    "type" : "fuel",
                    "id" : 13
                },
                {
                    "type" : "fuel",
                    "id" : 14
                },
                {
                    "type" : "fuel",
                    "id" : 15
                },
                {
                    "type" : "control",
                    "id" : 16
                },
                {
                    "type" : "fuel",
                    "id" : 17
                },
                {
                    "type" : "fuel",
                    "id" : 18
                },
                {
                    "type" : "fuel",
                    "id" : 19
                },
                {
                    "type" : "control",
                    "id" : 20
                },
                {
                    "type" : "fuel",
                    "id" : 21
                },
                {
                    "type" : "fuel",
                    "id" : 22
                },
                {
                    "type" : "fuel",
                    "id" : 23
                },
                {
                    "type" : "control",
                    "id" : 24
                },
                {
                    "type" : "fuel",
                    "id" : 25
                },
                {
                    "type" : "fuel",
                    "id" : 26
                },
                {
                    "type" : "fuel",
                    "id" : 27
                },
            ]
        }
        return g
    
    def fill_missing_entries(self, user_dict, default_dict, _path=""):
        result = user_dict.copy()
        missing = []

        for key, value in default_dict.items():
            full_key = f"{_path}.{key}" if _path else key

            if key not in result:
                print(key)
                result[key] = value
                # missing.append(f"'{full_key}': missing, replaced with {repr(value)}")
                missing.append((full_key, repr(value)))
            elif isinstance(value, dict) and isinstance(result[key], dict):
                # Recursively handle nested dictionaries
                result[key], nested_missing = self.fill_missing_entries(result[key], value, full_key)
                missing.extend(nested_missing)

        return result, missing #missing is array of tuple [(,), (,)]
