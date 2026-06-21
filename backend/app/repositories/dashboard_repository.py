from sqlalchemy import func

from app.models.incident import Incident

from app.models.incident_intelligence import (
    IncidentIntelligence
)

from app.models.location_statistics import (
    LocationStatistics
)


class DashboardRepository:

    @staticmethod
    def get_dashboard_summary(db):

        total_incidents = (
            db.query(
                Incident
            ).count()
        )

        emergency_count = (
            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.operational_priority
                == "EMERGENCY"
            )
            .count()
        )

        urgent_count = (
            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.operational_priority
                == "URGENT"
            )
            .count()
        )

        dispatch_count = (
            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.operational_priority
                == "DISPATCH"
            )
            .count()
        )

        monitor_count = (
            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.operational_priority
                == "MONITOR"
            )
            .count()
        )

        quick_count = (
            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.resolution_category
                == "Quick"
            )
            .count()
        )

        moderate_count = (
            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.resolution_category
                == "Moderate"
            )
            .count()
        )

        delayed_count = (
            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.resolution_category
                == "Delayed"
            )
            .count()
        )

        extended_count = (
            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.resolution_category
                == "Extended"
            )
            .count()
        )

        return {

            "total_incidents":
            total_incidents,

            "emergency_incidents":
            emergency_count,

            "urgent_incidents":
            urgent_count,

            "dispatch_incidents":
            dispatch_count,

            "monitor_incidents":
            monitor_count,

            "quick_resolution":
            quick_count,

            "moderate_resolution":
            moderate_count,

            "delayed_resolution":
            delayed_count,

            "extended_resolution":
            extended_count
        }

    @staticmethod
    def get_zone_analysis(db):

        zone_data = (

            db.query(

                Incident.zone,

                func.count(
                    Incident.id
                ).label(
                    "incident_count"
                )

            )

            .group_by(
                Incident.zone
            )

            .order_by(
                func.count(
                    Incident.id
                ).desc()
            )

            .all()

        )

        return [

            {
                "zone": zone,
                "incident_count": count
            }

            for zone, count in zone_data

        ]

    @staticmethod
    def get_resource_summary(db):

        resource_data = (

            db.query(

                IncidentIntelligence.resource_recommendation,

                func.count(
                    IncidentIntelligence.id
                ).label(
                    "count"
                )

            )

            .group_by(
                IncidentIntelligence.resource_recommendation
            )

            .order_by(
                func.count(
                    IncidentIntelligence.id
                ).desc()
            )

            .all()

        )

        return [

            {
                "resource": resource,
                "count": count
            }

            for resource, count in resource_data

        ]

    @staticmethod
    def get_congestion_summary(db):

        return {

            "low":

            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.congestion_level
                == "Low"
            )
            .count(),

            "medium":

            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.congestion_level
                == "Medium"
            )
            .count(),

            "high":

            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.congestion_level
                == "High"
            )
            .count(),

            "severe":

            db.query(
                IncidentIntelligence
            )
            .filter(
                IncidentIntelligence.congestion_level
                == "Severe"
            )
            .count()

        }

    @staticmethod
    def get_hotspots(
        db,
        limit: int = 10
    ):

        hotspots = (

            db.query(
                LocationStatistics
            )

            .order_by(
                LocationStatistics.risk_index
                .desc()
            )

            .limit(limit)

            .all()

        )

        return [

            {

                "zone":
                hotspot.zone,

                "junction":
                hotspot.junction,

                "police_station":
                hotspot.police_station,

                "historical_incidents":
                hotspot.historical_incidents,

                "historical_accidents":
                hotspot.historical_accidents,

                "historical_breakdowns":
                hotspot.historical_breakdowns,

                "road_closure_events":
                hotspot.road_closure_events,

                "risk_index":
                hotspot.risk_index

            }

            for hotspot in hotspots

        ]
    @staticmethod
    def get_police_workload(
        db,
        limit: int = 15
        ):
        stations = (
            db.query(

                LocationStatistics.police_station,

                func.sum(
                    LocationStatistics.historical_incidents
                ).label(
                    "historical_incidents"
                ),

                func.sum(
                    LocationStatistics.historical_accidents
                ).label(
                    "historical_accidents"
                ),

                func.sum(
                    LocationStatistics.historical_breakdowns
                ).label(
                    "historical_breakdowns"
                ),

                func.sum(
                    LocationStatistics.historical_construction
                ).label(
                    "historical_construction"
                ),

                func.sum(
                    LocationStatistics.road_closure_events
                ).label(
                    "road_closure_events"
                ),

                func.avg(
                    LocationStatistics.risk_index
                ).label(
                    "risk_index"
                )

            )

            .group_by(
                LocationStatistics.police_station
            )

            .order_by(
                func.sum(
                    LocationStatistics.historical_incidents
                ).desc()
            )

            .limit(limit)

            .all()

        )
        
        return [
            
            {

                "police_station":
                station.police_station,

                "historical_incidents":
                int(station.historical_incidents),

                "historical_accidents":
                int(station.historical_accidents),

                "historical_breakdowns":
                int(station.historical_breakdowns),

                "historical_construction":
                int(station.historical_construction),

                "road_closure_events":
                int(station.road_closure_events),

                "risk_index":
                round(
                    station.risk_index,
                    2
                )

            }

            for station in stations

        ]

    @staticmethod
    def get_risk_zones(
        db
    ):

        zones = (

            db.query(

                LocationStatistics.zone,

                func.avg(
                    LocationStatistics.risk_index
                ).label(
                    "avg_risk_index"
                ),

                func.sum(
                    LocationStatistics.historical_incidents
                ).label(
                    "total_incidents"
                ),

                func.count(
                    LocationStatistics.junction
                ).label(
                    "total_locations"
                )

            )

            .group_by(
                LocationStatistics.zone
            )

            .order_by(
                func.avg(
                    LocationStatistics.risk_index
                ).desc()
            )

            .all()

        )

        results = []

        for zone in zones:

            avg_risk = round(
                zone.avg_risk_index,
                2
            )

            if avg_risk >= 18:
                risk_level = "CRITICAL"

            elif avg_risk >= 14:
                risk_level = "HIGH"

            elif avg_risk >= 10:
                risk_level = "MEDIUM"

            else:
                risk_level = "LOW"

            results.append({

                "zone":
                zone.zone,

                "avg_risk_index":
                avg_risk,

                "total_incidents":
                int(
                    zone.total_incidents
                ),

                "total_locations":
                zone.total_locations,

                "risk_level":
                risk_level

            })

        return results
    

    @staticmethod
    def get_resource_demand(
        db
    ):
        
        total_breakdowns = (
            
            db.query(
                func.sum(
                    
                    LocationStatistics
                    .historical_breakdowns
                )

            )

            .scalar()

        ) or 0

        total_accidents = (

            db.query(

                func.sum(
                    LocationStatistics
                    .historical_accidents
                )

            )

            .scalar()

        ) or 0

        total_construction = (

            db.query(

                func.sum(
                    LocationStatistics
                    .historical_construction
                )

            )

            .scalar()

        ) or 0

        total_closures = (

            db.query(

                func.sum(
                    LocationStatistics
                    .road_closure_events
                )

            )

            .scalar()
            
            ) or 0

        demand = [

            {

                "resource":
                "Traffic Police Teams",

                "estimated_demand":
                int(
                    total_breakdowns +
                    total_accidents
                ),

                "priority":
                "HIGH"

            },

            {

                "resource":
                "Tow Vehicles",

                "estimated_demand":
                int(
                    total_breakdowns
                ),

                "priority":

                "CRITICAL"

                if total_breakdowns >= 1000

                else "HIGH"

            },

            {

                "resource":
                "Road Maintenance Crews",

                "estimated_demand":
                int(
                    total_construction +
                    total_closures
                ),

                "priority":
                "MEDIUM"

            }

        ]

        return sorted(

            demand,

            key=lambda x:
            x["estimated_demand"],

            reverse=True

        )
    
